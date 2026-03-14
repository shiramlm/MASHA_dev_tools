using System;
using System.Collections.Generic;
using System.IO;
using BK5490C_DMM_Driver;
using BK2565_SCOPE_Driver;
using ITECH2700TcpDriver;
using NationalInstruments.DAQmx;

namespace MASHA_Wrapper
{
    /// <summary>
    /// Singleton manager for all hardware drivers.
    /// OTM creates wrapper class instances via parameterless constructors,
    /// so hardware must be managed through static/shared state.
    /// </summary>
    public static class HardwareManager
    {
        private static readonly object _lock = new object();
        private static bool _initialized;

        // Driver instances
        private static Bk5490cDmm _dmm;
        private static ITECH2700TcpDriver.ITECH2700TcpDriver _ps;
        private static BK2565_SCOPE_Driver.BK2565B_Driver _scope;
        private static MatrixDriver _matrix;

        // Configuration (per-section from Config.ini)
        private static Dictionary<string, string> _dmmConfig;
        private static Dictionary<string, string> _psConfig;
        private static Dictionary<string, string> _scopeConfig;
        private static Dictionary<string, int> _psChannels;
        private static Dictionary<string, double> _psVoltages;
        private static Dictionary<string, string> _psDefaults;
        private static Dictionary<string, string> _yavConfig;
        private static Dictionary<string, string> _daqmxConfig;
        private static Dictionary<string, string> _aoChannels;
        private static Dictionary<string, string> _counterChannels;

        // DAQmx AO tasks (one per channel, reused across calls)
        private static Dictionary<string, NationalInstruments.DAQmx.Task> _aoTasks;

        // DAQmx Counter state
        private static NationalInstruments.DAQmx.Task _counterTask;
        private static string _counterMode;

        // DMM state (set by DMM_SETUP, used by DMM_READ)
        private static string _dmmMode;
        private static double? _dmmRange;

        // Config.ini location: same folder as the DLL
        private static string ConfigPath
        {
            get
            {
                string dllDir = Path.GetDirectoryName(
                    System.Reflection.Assembly.GetExecutingAssembly().Location);
                return Path.Combine(dllDir, "Config.ini");
            }
        }

        /// <summary>
        /// Initialize all hardware. Called lazily on first use.
        /// </summary>
        public static void EnsureInitialized()
        {
            try
            {
                if (_initialized) return;
                lock (_lock)
                {
                    if (_initialized) return;

                    LoadConfig();
                    _initialized = true;
                    MashaLogger.Log("HardwareManager", "EnsureInitialized", "Config loaded");
                }
            }
            catch (System.Exception ex)
            {
                MashaLogger.Log("HardwareManager", "EnsureInitialized", $"Failed to initialize hardware: {ex.Message}");
                throw;
            }
        }

        #region DMM

        /// <summary>
        /// Get or create the DMM driver instance.
        /// </summary>
        public static Bk5490cDmm GetDmm(string deviceName = "DMM-1")
        {
            EnsureInitialized();
            if (_dmm == null)
            {
                lock (_lock)
                {
                    if (_dmm == null)
                    {
                        try
                        {
                            string ip = GetRequiredParam(_dmmConfig, "IP", "DMM");
                            int port = int.Parse(GetRequiredParam(_dmmConfig, "Port", "DMM"));
                            int timeout = int.Parse(GetRequiredParam(_dmmConfig, "Timeout", "DMM"));
                            _dmm = new Bk5490cDmm(ip, port, timeout);
                            _dmm.Open();
                            string idn = _dmm.Identify();
                            MashaLogger.Log("HardwareManager", "GetDmm", $"Connected to DMM at {ip}:{port}, IDN={idn}");
                            _dmm.Reset();
                            _dmm.SetRemote();
                        }
                        catch (System.Exception)
                        {
                            if (_dmm != null)
                            {
                                try { _dmm.Close(); } catch { }
                                _dmm = null;
                            }
                            MashaLogger.Log("HardwareManager", "GetDmm", $"Failed to connect to DMM, check Config.ini and hardware connection");
                            throw;
                        }

                    }
                }
            }
            return _dmm;
        }

        /// <summary>
        /// Store the current DMM measurement mode (set by DMM_SETUP).
        /// </summary>
        public static void SetDmmMode(string mode, double? range)
        {
            _dmmMode = mode;
            _dmmRange = range;
            MashaLogger.Log("HardwareManager", "SetDmmMode", $"Mode set to '{mode}', Range={range}");
        }

        /// <summary>
        /// Get the current DMM measurement mode.
        /// </summary>
        public static string GetDmmMode() => _dmmMode;

        /// <summary>
        /// Get the current DMM range (null = auto).
        /// </summary>
        public static double? GetDmmRange()
        {
            return _dmmRange;
        }

        /// <summary>
        /// Get the DMM settle delay in ms from [DMM] SettleDelay in Config.ini.
        /// </summary>
        public static int GetDmmSettleDelay()
        {
            EnsureInitialized();
            string val = GetRequiredParam(_dmmConfig, "SettleDelay", "DMM");
            return int.Parse(val);
        }

        #endregion

        #region Power Supply

        /// <summary>
        /// Get or create the ITECH2700 power supply driver instance.
        /// Connection params read from [PS] in Config.ini.
        /// </summary>
        public static ITECH2700TcpDriver.ITECH2700TcpDriver GetPs(string supplyName = "PS-01")
        {
            EnsureInitialized();
            if (_ps == null)
            {
                lock (_lock)
                {
                    if (_ps == null)
                    {
                        try
                        {
                            string ip = GetRequiredParam(_psConfig, "IP", "PS");
                            int port = int.Parse(GetRequiredParam(_psConfig, "Port", "PS"));
                            int timeout = int.Parse(GetRequiredParam(_psConfig, "Timeout", "PS"));
                            _ps = new ITECH2700TcpDriver.ITECH2700TcpDriver(ip, port, timeout);
                            _ps.Open();
                            string idn = _ps.Identify();
                            MashaLogger.Log("HardwareManager", "GetPs", $"PS connected at {ip}:{port}, IDN={idn}");
                        }
                        catch (System.Exception ex)
                        {
                            if (_ps != null)
                            {
                                try { _ps.Dispose(); } catch { }
                                _ps = null;
                            }
                            MashaLogger.Log("HardwareManager", "GetPs", $"Failed to connect to PS: {ex.Message}");
                            throw;
                        }
                    }
                }
            }
            return _ps;
        }


        /// <summary>
        /// Turn off all PS outputs.
        /// </summary>
        public static void ClosePs()
        {
            if (_ps != null)
            {
                _ps.ALL_OutputOff();
                MashaLogger.Log("HardwareManager", "ClosePs", "All PS outputs turned off");
            }
        }

        /// <summary>
        /// Get the ITECH2700 channel string for a device name like "+24V(PS-01)" or "PS-01".
        /// Returns channel as string (e.g., "1") for the new TcpDriver API.
        /// </summary>
        public static string GetPsChannel(string deviceName)
        {
            EnsureInitialized();
            if (_psChannels != null && _psChannels.ContainsKey(deviceName))
                return _psChannels[deviceName].ToString();

            // Try to parse from device name pattern: PS-NN -> channel NN
            if (deviceName.StartsWith("PS-") && int.TryParse(deviceName.Substring(3), out int ch))
                return ch.ToString();

            throw new ArgumentException($"Unknown PS device/channel: {deviceName}");
        }

        /// <summary>
        /// Get the default voltage for a PS device name from [PS_Voltage] config section.
        /// </summary>
        public static double GetPsVoltage(string deviceName)
        {
            EnsureInitialized();
            if (_psVoltages != null && _psVoltages.ContainsKey(deviceName))
                return _psVoltages[deviceName];

            throw new InvalidOperationException($"Missing voltage for '{deviceName}' in [PS_Voltage] section of Config.ini");
        }

        /// <summary>
        /// Get the default current limit from [PS_DEFAULTS] CurrentLimit in Config.ini.
        /// </summary>
        public static double GetPsCurrentLimit()
        {
            EnsureInitialized();
            if (_psDefaults != null && _psDefaults.ContainsKey("CurrentLimit"))
            {
                double val;
                if (double.TryParse(_psDefaults["CurrentLimit"],
                    System.Globalization.NumberStyles.Float,
                    System.Globalization.CultureInfo.InvariantCulture, out val))
                    return val;
            }
            throw new InvalidOperationException("Missing required parameter 'CurrentLimit' in [PS_DEFAULTS] section of Config.ini");
        }

        #endregion

        #region Scope

        /// <summary>
        /// Get or create the BK2565 oscilloscope driver instance.
        /// Connection params read from [SCOPE] in Config.ini.
        /// </summary>
        public static BK2565_SCOPE_Driver.BK2565B_Driver GetScope()
        {
            EnsureInitialized();
            if (_scope == null)
            {
                lock (_lock)
                {
                    if (_scope == null)
                    {
                        try
                        {
                            string ip = GetRequiredParam(_scopeConfig, "IP", "SCOPE");
                            int port = int.Parse(GetRequiredParam(_scopeConfig, "Port", "SCOPE"));
                            int timeout = int.Parse(GetRequiredParam(_scopeConfig, "Timeout", "SCOPE"));
                            _scope = new BK2565_SCOPE_Driver.BK2565B_Driver(ip, port, timeout);
                            _scope.Open();
                            string idn = _scope.Identify();
                            MashaLogger.Log("HardwareManager", "GetScope", $"Connected to scope at {ip}:{port}, IDN={idn}");
                            _scope.Reset();
                        }
                        catch (Exception ex)
                        {
                            if (_scope != null)
                            {
                                try { _scope.Dispose(); } catch { }
                                _scope = null;
                            }
                            MashaLogger.Log("HardwareManager", "GetScope", $"Failed to connect to scope: {ex.Message}");
                            throw;
                        }
                    }
                }
            }
            return _scope;
        }

        #endregion

        #region YAV Card

        /// <summary>
        /// Get the YAV module name from [YAV] Name in Config.ini.
        /// </summary>
        public static string GetYavName()
        {
            EnsureInitialized();
            return GetRequiredParam(_yavConfig, "Name", "YAV");
        }

        #endregion

        #region Matrix

        /// <summary>
        /// Get or create the Matrix driver instance.
        /// </summary>
        public static MatrixDriver GetMatrix()
        {
            EnsureInitialized();
            if (_matrix == null)
            {
                lock (_lock)
                {
                    if (_matrix == null)
                    {
                        _matrix = new MatrixDriver(ConfigPath);
                        MashaLogger.Log("HardwareManager", "GetMatrix", $"Loaded from {ConfigPath}");
                    }
                }
            }
            return _matrix;
        }

        #endregion

        #region Device Resolution

        /// <summary>
        /// Parse device name (e.g., "DMM-1") to OutputDevice enum.
        /// </summary>
        public static OutputDevice ParseOutputDevice(string device)
        {
            switch (device.ToUpperInvariant())
            {
                case "DMM-1":
                case "DMM":
                    return OutputDevice.DMM;
                case "SCOPE":
                case "SCOPE-1":
                    return OutputDevice.SCOPE;
                default:
                    MashaLogger.Log("HardwareManager", "ParseOutputDevice", $"Unknown device '{device}', defaulting to DMM");
                    return OutputDevice.DMM;
            }
        }

        #endregion

        #region DAQmx (NI PCIe-6738)

        /// <summary>
        /// Get the DAQmx device name from [DAQMX] Device in Config.ini (e.g., "Dev1").
        /// </summary>
        public static string GetDaqmxDevice()
        {
            EnsureInitialized();
            return GetRequiredParam(_daqmxConfig, "Device", "DAQMX");
        }

        /// <summary>
        /// Resolve a logical channel name to a full DAQmx physical AO channel string.
        /// E.g., "D2A0" -> "Dev1/ao0", "A-J9/25" -> "Dev1/ao4"
        /// </summary>
        public static string GetAoChannel(string name)
        {
            EnsureInitialized();
            string device = GetRequiredParam(_daqmxConfig, "Device", "DAQMX");

            if (_aoChannels.ContainsKey(name))
                return $"{device}/ao{_aoChannels[name]}";

            // Also try with D2A- prefix normalized (e.g., "D2A-2" -> "D2A2")
            string normalized = name.Replace("D2A-", "D2A");
            if (_aoChannels.ContainsKey(normalized))
                return $"{device}/ao{_aoChannels[normalized]}";

            throw new ArgumentException($"Unknown AO channel '{name}'. Add it to [AO_CHANNELS] in Config.ini");
        }

        /// <summary>
        /// Resolve a logical counter name to a full DAQmx physical counter channel string.
        /// E.g., "CNTR-CH1" -> "Dev1/ctr0"
        /// </summary>
        public static string GetCounterChannel(string name)
        {
            EnsureInitialized();
            string device = GetRequiredParam(_daqmxConfig, "Device", "DAQMX");

            if (_counterChannels.ContainsKey(name))
                return $"{device}/{_counterChannels[name]}";

            throw new ArgumentException($"Unknown counter channel '{name}'. Add it to [COUNTER_CHANNELS] in Config.ini");
        }

        /// <summary>
        /// Write a DC voltage to an AO channel.
        /// Each call creates a fresh task to avoid stale-resource issues.
        /// PCIe-6738 holds its last output value after task disposal.
        /// </summary>
        public static void WriteAoVoltage(string channelName, double voltage)
        {
            EnsureInitialized();
            lock (_lock)
            {
                string physChannel = GetAoChannel(channelName);
                string safeName = channelName.Replace("/", "_").Replace(";", "_").Replace("-", "_");

                // Dispose any existing task on this channel first
                StopAoChannelInternal(channelName);

                var task = CreateAoTask(safeName, physChannel);
                var writer = new AnalogSingleChannelWriter(task.Stream);
                writer.WriteSingleSample(true, voltage);
                _aoTasks[channelName] = task;

                MashaLogger.Log("HardwareManager", "WriteAoVoltage",
                    $"'{channelName}' ({physChannel}) = {voltage}V");
            }
        }

        /// <summary>
        /// Create a new DAQmx AO task for a physical channel.
        /// </summary>
        private static NationalInstruments.DAQmx.Task CreateAoTask(string safeName, string physChannel)
        {
            var task = new NationalInstruments.DAQmx.Task($"AO_{safeName}");
            task.AOChannels.CreateVoltageChannel(physChannel, "",
                -10.0, 10.0, AOVoltageUnits.Volts);
            return task;
        }

        /// <summary>
        /// Stop and dispose the AO task for a channel. Writes 0V before stopping.
        /// </summary>
        public static void StopAoChannel(string channelName)
        {
            EnsureInitialized();
            lock (_lock)
            {
                NationalInstruments.DAQmx.Task task;
                if (_aoTasks.TryGetValue(channelName, out task))
                {
                    try
                    {
                        // Write 0V before stopping
                        var writer = new AnalogSingleChannelWriter(task.Stream);
                        writer.WriteSingleSample(true, 0.0);
                    }
                    catch { }

                    try { task.Dispose(); } catch { }
                    _aoTasks.Remove(channelName);
                    MashaLogger.Log("HardwareManager", "StopAoChannel",
                        $"Stopped AO channel '{channelName}'");
                }
            }
        }

        /// <summary>
        /// Generate a continuous AC (sine) waveform on an AO channel.
        /// </summary>
        public static void WriteAoWaveform(string channelName, double amplitude, double frequency)
        {
            EnsureInitialized();
            lock (_lock)
            {
                // Stop existing task on this channel if any
                StopAoChannelInternal(channelName);

                string physChannel = GetAoChannel(channelName);
                string safeName = channelName.Replace("/", "_").Replace(";", "_").Replace("-", "_");
                var task = new NationalInstruments.DAQmx.Task($"AO_AC_{safeName}");

                // Sample rate: at least 1000 samples/cycle, min 10kHz
                double sampleRate = Math.Max(frequency * 1000, 10000);
                int samplesPerBuffer = (int)(sampleRate / frequency);

                task.AOChannels.CreateVoltageChannel(physChannel, "",
                    -10.0, 10.0, AOVoltageUnits.Volts);
                task.Timing.ConfigureSampleClock("", sampleRate,
                    SampleClockActiveEdge.Rising,
                    SampleQuantityMode.ContinuousSamples, samplesPerBuffer);

                // Generate one cycle of sine wave
                double[] waveform = new double[samplesPerBuffer];
                for (int i = 0; i < samplesPerBuffer; i++)
                {
                    waveform[i] = amplitude * Math.Sin(2.0 * Math.PI * i / samplesPerBuffer);
                }

                var writer = new AnalogSingleChannelWriter(task.Stream);
                writer.WriteMultiSample(false, waveform);
                task.Start();

                _aoTasks[channelName] = task;
                MashaLogger.Log("HardwareManager", "WriteAoWaveform",
                    $"'{channelName}' ({physChannel}) AC: {amplitude}V @ {frequency}Hz, rate={sampleRate}");
            }
        }

        /// <summary>
        /// Create and configure a counter input task for measurement.
        /// </summary>
        public static void SetupCounter(string mode, double levelA, double levelB)
        {
            EnsureInitialized();
            lock (_lock)
            {
                // Dispose existing counter task
                if (_counterTask != null)
                {
                    try { _counterTask.Dispose(); } catch { }
                    _counterTask = null;
                }

                string ch1 = GetCounterChannel("CNTR-CH1");
                _counterMode = mode.Trim().ToUpperInvariant();
                _counterTask = new NationalInstruments.DAQmx.Task("Counter");

                if (_counterMode == "TIME A-B")
                {

                }
                else if (_counterMode == "P WIDTH A")
                {

                }
                else
                {
                    throw new ArgumentException($"Unknown counter mode: '{mode}'. Expected 'TIME A-B' or 'P WIDTH A'");
                }

                MashaLogger.Log("HardwareManager", "SetupCounter",
                    $"Counter configured: mode={_counterMode}, ch={ch1}, levelA={levelA}, levelB={levelB}");
            }
        }

        /// <summary>
        /// Read a single measurement from the configured counter task.
        /// </summary>
        public static double ReadCounter()
        {
            EnsureInitialized();
            lock (_lock)
            {
                if (_counterTask == null)
                    throw new InvalidOperationException("Counter not configured. Call SetupCounter (TC_SETUP) first.");

                var reader = new CounterSingleChannelReader(_counterTask.Stream);
                double result = reader.ReadSingleSampleDouble();
                MashaLogger.Log("HardwareManager", "ReadCounter",
                    $"mode={_counterMode}, result={result}");
                return result;
            }
        }

        /// <summary>
        /// Generate digital pulse(s) using DAQmx Counter Output (CO).
        /// Creates a finite pulse train on the counter output channel.
        /// </summary>
        public static void GeneratePulse(string target, int pulseCount)
        {
            EnsureInitialized();
            lock (_lock)
            {
                string device = GetRequiredParam(_daqmxConfig, "Device", "DAQMX");
                // Use ctr0 output by default; could be mapped via config if needed
                string coChannel = $"{device}/ctr0";

                string safeTarget = target.Replace("/", "_").Replace(";", "_").Replace("-", "_");
                using (var task = new NationalInstruments.DAQmx.Task($"CO_Pulse_{safeTarget}"))
                {
                    // Create a CO pulse channel: idle low, 0.001s low time, 0.001s high time
                    task.COChannels.CreatePulseChannelTime(coChannel, "",
                        COPulseTimeUnits.Seconds,
                        COPulseIdleState.Low,
                        0.0,          // initial delay (seconds)
                        0.001,        // low time (seconds)
                        0.001);       // high time (seconds)

                    // Configure finite pulse generation
                    task.Timing.ConfigureImplicit(SampleQuantityMode.FiniteSamples, pulseCount);

                    task.Start();
                    task.WaitUntilDone(10000); // 10 second timeout
                    task.Stop();

                    MashaLogger.Log("HardwareManager", "GeneratePulse",
                        $"Generated {pulseCount} pulse(s) on {coChannel} for target '{target}'");
                }
            }
        }

        /// <summary>
        /// Internal: stop AO channel without outer lock.
        /// </summary>
        private static void StopAoChannelInternal(string channelName)
        {
            NationalInstruments.DAQmx.Task task;
            if (_aoTasks.TryGetValue(channelName, out task))
            {
                try { task.Dispose(); } catch { }
                _aoTasks.Remove(channelName);
            }
        }

        #endregion

        #region Config Loading

        private static void LoadConfig()
        {
            _dmmConfig = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            _psConfig = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            _scopeConfig = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            _psChannels = new Dictionary<string, int>(StringComparer.OrdinalIgnoreCase);
            _psVoltages = new Dictionary<string, double>(StringComparer.OrdinalIgnoreCase);
            _psDefaults = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            _yavConfig = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            _daqmxConfig = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            _aoChannels = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            _counterChannels = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            _aoTasks = new Dictionary<string, NationalInstruments.DAQmx.Task>(StringComparer.OrdinalIgnoreCase);

            if (!File.Exists(ConfigPath))
            {
                throw new FileNotFoundException($"Config.ini not found at: {ConfigPath}");
            }

            string currentSection = "";
            foreach (var line in File.ReadAllLines(ConfigPath))
            {
                var trimmed = line.Trim();
                if (string.IsNullOrEmpty(trimmed) || trimmed.StartsWith(";"))
                    continue;

                if (trimmed.StartsWith("[") && trimmed.EndsWith("]"))
                {
                    currentSection = trimmed.Substring(1, trimmed.Length - 2).ToUpperInvariant();
                    continue;
                }

                if (!trimmed.Contains("="))
                    continue;

                var parts = trimmed.Split(new[] { '=' }, 2);
                var key = parts[0].Trim();
                var value = parts[1].Trim();

                switch (currentSection)
                {
                    case "DMM":
                        _dmmConfig[key] = value;
                        break;
                    case "PS":
                        _psConfig[key] = value;
                        break;
                    case "SCOPE":
                        _scopeConfig[key] = value;
                        break;
                    case "PS_CHANNELS":
                        int chNum;
                        if (int.TryParse(value, out chNum))
                            _psChannels[key] = chNum;
                        break;
                    case "PS_VOLTAGE":
                        double volt;
                        if (double.TryParse(value, System.Globalization.NumberStyles.Float,
                            System.Globalization.CultureInfo.InvariantCulture, out volt))
                            _psVoltages[key] = volt;
                        break;
                    case "PS_DEFAULTS":
                        _psDefaults[key] = value;
                        break;
                    case "YAV":
                        _yavConfig[key] = value;
                        break;
                    case "DAQMX":
                        _daqmxConfig[key] = value;
                        break;
                    case "AO_CHANNELS":
                        _aoChannels[key] = value;
                        break;
                    case "COUNTER_CHANNELS":
                        _counterChannels[key] = value;
                        break;
                }
            }
        }

        /// <summary>
        /// Get a required parameter from a config section. Throws if missing.
        /// </summary>
        private static string GetRequiredParam(Dictionary<string, string> section, string key, string sectionName)
        {
            if (section != null && section.ContainsKey(key))
                return section[key];
            throw new InvalidOperationException($"Missing required parameter '{key}' in [{sectionName}] section of Config.ini");
        }

        #endregion

        #region Cleanup

        /// <summary>
        /// Dispose all hardware connections. Call at test session end.
        /// </summary>
        public static void Shutdown()
        {
            lock (_lock)
            {
                if (_dmm != null) { try { _dmm.Dispose(); } catch { } _dmm = null; }
                if (_ps != null) { try { _ps.Dispose(); } catch { } _ps = null; }
                if (_scope != null) { try { _scope.Dispose(); } catch { } _scope = null; }
                if (_aoTasks != null)
                {
                    foreach (var task in _aoTasks.Values)
                    {
                        try { task.Dispose(); } catch { }
                    }
                    _aoTasks.Clear();
                }
                if (_counterTask != null) { try { _counterTask.Dispose(); } catch { } _counterTask = null; }
                _matrix = null;
                _initialized = false;
                MashaLogger.Log("HardwareManager", "Shutdown", "All hardware disconnected");
            }
        }

        #endregion
    }
}
