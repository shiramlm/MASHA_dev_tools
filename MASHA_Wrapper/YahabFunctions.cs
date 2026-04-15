using System;
using System.Collections.Generic;
using System.IO;
using System.IO.Ports;
using System.Threading;

[assembly: System.Runtime.CompilerServices.InternalsVisibleTo("MASHA_Wrapper.Tests")]

namespace MASHA_Wrapper
{
    /// <summary>
    /// Result returned by TST_YAHAB.
    /// OTM accesses Status (string) and Value (double) as separate output variables.
    /// </summary>
    public class YahabResult
    {
        /// <summary>"OK", "$2000", or "ERR ..." on failure.</summary>
        public string Status { get; set; }

        /// <summary>Voltage (ADC reads), raw integer (register reads), 0 for writes.</summary>
        public double Value { get; set; }
    }

    /// <summary>
    /// YAHAB card communication via direct RS232 (SerialPort).
    ///
    /// Architecture:
    ///   OTM → TST_YAHAB (C#) ──SerialPort──▶ FPGA ──RS485──▶ YAHAB
    ///
    /// Config (MASHA_Wrapper/Config.ini):
    ///   [YAHAB]
    ///   ComPort  = COM12
    ///   Baudrate = 230400
    ///
    /// For manual debugging use yahab_server.py (standalone, no connection to this DLL).
    /// </summary>
    public class YahabFunctions
    {
        // ── Constants ─────────────────────────────────────────────────────────
        private const int    MAX_FRAME_LEN    = 35;
        private const double RESPONSE_TIMEOUT = 2.0;   // seconds

        // ── Serial port (persistent, shared across all TST_YAHAB calls) ───────
        private static SerialPort    _serial;
        private static readonly object _lock = new object();

        // ── Config ────────────────────────────────────────────────────────────
        private static readonly string _comPort;
        private static readonly int    _baudRate;

        // ADC: voltage = ((raw & 0x0FFF) - AdcOffset) * AdcRange / AdcResolution
        private static readonly double _adcOffset;
        private static readonly double _adcRange;
        private static readonly double _adcResolution;

        // DAC: raw = round((voltage * DacResolution / DacRange) + DacOffset), clamped [0, 4095]
        private static readonly double _dacOffset;
        private static readonly double _dacRange;
        private static readonly double _dacResolution;
        private static readonly int    _drainReadMs;
        private static readonly int    _drainWriteMs;

        static YahabFunctions()
        {
            string dllDir  = Path.GetDirectoryName(
                System.Reflection.Assembly.GetExecutingAssembly().Location);
            string ini     = Path.Combine(dllDir, "Config.ini");
            _comPort       = ReadIni(ini, "YAHAB", "ComPort",       "COM1");
            _baudRate      = ParseInt(ReadIni(ini, "YAHAB", "Baudrate",      "230400"), 230400);
            _adcOffset     = ParseDbl(ReadIni(ini, "YAHAB", "AdcOffset",     "2048"),  2048);
            _adcRange      = ParseDbl(ReadIni(ini, "YAHAB", "AdcRange",       "20"),     20);
            _adcResolution = ParseDbl(ReadIni(ini, "YAHAB", "AdcResolution", "4096"),  4096);
            _dacOffset     = ParseDbl(ReadIni(ini, "YAHAB", "DacOffset",     "2048"),  2048);
            _dacRange      = ParseDbl(ReadIni(ini, "YAHAB", "DacRange",       "20"),     20);
            _dacResolution = ParseDbl(ReadIni(ini, "YAHAB", "DacResolution", "4096"),  4096);
            _maxRetries    = ParseInt(ReadIni(ini, "YAHAB", "MaxRetries",      "3"),       3);
            _drainReadMs   = ParseInt(ReadIni(ini, "YAHAB", "DrainReadMs",    "100"),    100);
            _drainWriteMs  = ParseInt(ReadIni(ini, "YAHAB", "DrainWriteMs",   "50"),      50);
        }

        private static int    ParseInt(string s, int    def) => int.TryParse(s, out int i) ? i : def;
        private static double ParseDbl(string s, double def) => double.TryParse(s,
            System.Globalization.NumberStyles.Any,
            System.Globalization.CultureInfo.InvariantCulture, out double d) ? d : def;

        // ── Public API ────────────────────────────────────────────────────────

        /// <summary>
        /// Write or read from YAHAB card register via FPGA RS232.
        ///
        /// Parameters from OTM (matching RADA TXT format):
        ///   command   = "$00C6"  (hex, low byte = YAHAB command byte)
        ///   address   = "$4008"  (hex, 16-bit or 20-bit address)
        ///   value     = "$0800"  (hex data for writes; voltage "9V" for C7; mask for reads; "-" to ignore)
        ///   direction = "-"      (write) or variable name (read)
        ///
        /// Returns YahabResult with Status and Value set.
        /// </summary>
        public YahabResult TST_YAHAB(string command, string address, string value, string direction)
        {
            byte   cmdByte = ParseCmdByte(command);
            bool   isWrite = (cmdByte % 2 == 1);
            string mode    = isWrite ? "WRITE" : "READ";

            MashaLogger.Log("YahabFunctions", "TST_YAHAB",
                $">>> {mode} | cmd={command} addr={address} value={value} dir={direction}");

            var result = new YahabResult { Status = "ERR", Value = 0 };
            try
            {
                byte[] payload = BuildPayload(command, address, value);

                MashaLogger.Log("YahabFunctions", "TST_YAHAB",
                    $"    TX bytes ({payload.Length}): {BytesToHex(payload)}");

                byte[] response;
                lock (_lock)
                {
                    EnsureSerialOpen();
                    response = SendYahabCommand(payload);
                }

                ParseServerResponse(response, command, result, payload);
                ApplyMaskIfRegisterRead(cmdByte, isWrite, value, result);

                MashaLogger.Log("YahabFunctions", "TST_YAHAB",
                    $"<<< {mode} | Status={result.Status} Value={result.Value:F6}");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("YahabFunctions", "TST_YAHAB",
                    $"!!! EXCEPTION: {ex.Message}");
                result.Status = "ERR " + ex.Message;
                result.Value  = 0;
            }

            return result;
        }

        // ── RS232 frame protocol ──────────────────────────────────────────────
        // Port of yahab_server.py build_frame / verify_checksum / parse_response_from_buffer

        /// <summary>
        /// Wrap payload in [Length][Payload][Checksum] RS232 frame.
        /// Checksum = (256 - ((length + sum(payload)) % 256)) % 256
        /// </summary>
        internal static byte[] BuildFrame(byte[] payload)
        {
            int length = payload.Length;
            int total  = length;
            foreach (byte b in payload) total += b;
            int checksum = (256 - (total % 256)) % 256;

            var frame = new byte[1 + length + 1];
            frame[0] = (byte)length;
            Array.Copy(payload, 0, frame, 1, length);
            frame[frame.Length - 1] = (byte)checksum;
            return frame;
        }

        /// <summary>Sum of all frame bytes mod 256 == 0 → valid checksum.</summary>
        internal static bool VerifyChecksum(byte[] frame)
        {
            if (frame.Length < 2) return false;
            int sum = 0;
            foreach (byte b in frame) sum += b;
            return (sum % 256) == 0;
        }

        /// <summary>
        /// Scan buffer for a valid YAHAB data frame.
        /// Skips single-byte status/command bytes (0xA8–0xAB).
        /// Returns payload bytes + sets consumed to bytes used, or returns null if incomplete.
        /// Port of parse_response_from_buffer() in yahab_server.py.
        /// </summary>
        internal static byte[] ParseFrameFromBuffer(List<byte> buf, out int consumed)
        {
            consumed = 0;
            int i = 0;
            while (i < buf.Count)
            {
                byte b = buf[i];

                // Single-byte protocol bytes — skip (0xA8..0xAB)
                if (b >= 0xA8 && b <= 0xAB) { i++; continue; }

                // Data frame: first byte = payload length (1..MAX_FRAME_LEN)
                if (b >= 1 && b <= MAX_FRAME_LEN)
                {
                    int expected = b + 2;   // length byte + payload + checksum byte
                    if (buf.Count - i < expected) break;   // need more data

                    var frame = buf.GetRange(i, expected).ToArray();
                    if (VerifyChecksum(frame))
                    {
                        var p = new byte[b];
                        Array.Copy(frame, 1, p, 0, b);
                        consumed = i + expected;
                        return p;
                    }
                    // Bad checksum — skip this byte and retry
                    i++; continue;
                }

                // Invalid byte — skip
                i++;
            }
            return null;
        }

        /// <summary>
        /// Send YAHAB command over RS232 and return response payload bytes.
        /// Retries up to _maxRetries times on timeout (mirrors GPATS/SRC/TSTYAHAB.C retry_num=5).
        /// Returns null on timeout after all retries.
        /// </summary>
        private static readonly int _maxRetries;

        private static byte[] SendYahabCommand(byte[] payload)
        {
            for (int attempt = 1; attempt <= _maxRetries; attempt++)
            {
                byte[] result = SendYahabCommandOnce(payload);
                if (result != null) return result;
                MashaLogger.Log("YahabFunctions", "SendCmd",
                    $"    RETRY {attempt}/{_maxRetries}");
            }
            return null;
        }

        private static byte[] SendYahabCommandOnce(byte[] payload)
        {
            byte cmd = payload[0];

            // Minimum payload length to accept (skip short echo frames):
            //   C6/C8  — ADC/R2D:         3-byte echo + 2-byte data = 5 bytes total
            //   C4/C2/D4/D2 — register:   4-byte echo + 2-byte data = 6 bytes total
            //   All write commands:        any frame starting with cmd byte (min = 1)
            int minLen;
            if (cmd == 0xC6 || cmd == 0xC8)
                minLen = 5;
            else if (cmd == 0xC4 || cmd == 0xC2 || cmd == 0xD4 || cmd == 0xD2)
                minLen = 6;
            else
                minLen = 1;

            // Clear RX buffer before sending
            _serial.DiscardInBuffer();

            // Send frame + READY trigger (0xAA triggers FPGA execution)
            byte[] frame = BuildFrame(payload);
            _serial.Write(frame, 0, frame.Length);
            Thread.Sleep(5);   // 5 ms gap — mirrors Python time.sleep(0.005)
            _serial.Write(new byte[] { 0xAA }, 0, 1);

            MashaLogger.Log("YahabFunctions", "SendCmd",
                $"    TX frame: {BytesToHex(frame)} + AA  (cmd=0x{cmd:X2} minLen={minLen}B)");

            var    rxBuf   = new List<byte>();
            byte[] result  = null;
            var    deadline = DateTime.UtcNow.AddSeconds(RESPONSE_TIMEOUT);

            while (DateTime.UtcNow < deadline)
            {
                int waiting = _serial.BytesToRead;
                if (waiting > 0)
                {
                    var tmp = new byte[waiting];
                    _serial.Read(tmp, 0, waiting);
                    rxBuf.AddRange(tmp);
                }

                // Try to extract valid frames from the buffer
                while (rxBuf.Count > 0)
                {
                    byte[] fragment = ParseFrameFromBuffer(rxBuf, out int consumed);
                    if (fragment == null) break;   // need more bytes
                    rxBuf.RemoveRange(0, consumed);

                    // Skip stale leftover from a previous command
                    if (fragment[0] != cmd)
                    {
                        MashaLogger.Log("YahabFunctions", "SendCmd",
                            $"    SKIP stale: {BytesToHex(fragment)} (want 0x{cmd:X2})");
                        continue;
                    }

                    // Skip short echo frames (e.g., 3-byte C6 echo before the full 5-byte result)
                    if (fragment.Length < minLen)
                    {
                        MashaLogger.Log("YahabFunctions", "SendCmd",
                            $"    SKIP short: {BytesToHex(fragment)} ({fragment.Length}B < {minLen}B)");
                        continue;
                    }

                    result = fragment;
                    break;
                }

                if (result != null) break;
                Thread.Sleep(10);   // mirrors Python time.sleep(0.01)
            }

            if (result == null)
            {
                MashaLogger.Log("YahabFunctions", "SendCmd", "    TIMEOUT waiting for response");
                return null;
            }

            MashaLogger.Log("YahabFunctions", "SendCmd",
                $"    RX response: {BytesToHex(result)} ({result.Length}B)");

            // Drain: for read commands (C6/C8/C4/C2/D4/D2), the FPGA sometimes sends
            // a second delayed full-response frame ~200ms after the first.
            // Use a longer drain to flush it before the next command.
            int drainMs = (cmd == 0xC6 || cmd == 0xC8 ||
                           cmd == 0xC4 || cmd == 0xC2 ||
                           cmd == 0xD4 || cmd == 0xD2) ? _drainReadMs : _drainWriteMs;
            Thread.Sleep(drainMs);
            _serial.DiscardInBuffer();

            return result;
        }

        // ── Serial connection ─────────────────────────────────────────────────

        private static void EnsureSerialOpen()
        {
            if (_serial != null && _serial.IsOpen) return;

            try
            {
                _serial?.Dispose();
                _serial = new SerialPort(_comPort, _baudRate, Parity.Even, 8, StopBits.One)
                {
                    ReadTimeout  = 50,    // ms — mirrors Python timeout=0.05
                    WriteTimeout = 1000,
                };
                _serial.Open();
                MashaLogger.Log("YahabFunctions", "Serial",
                    $"Opened {_comPort} @ {_baudRate} baud");
            }
            catch (Exception ex)
            {
                throw new Exception(
                    $"Cannot open serial port {_comPort}. " +
                    $"Check Config.ini [YAHAB] ComPort and hardware connection. Error: {ex.Message}");
            }
        }

        // ── Payload builder ───────────────────────────────────────────────────

        /// <summary>
        /// Build the raw YAHAB byte sequence to send through the FPGA.
        ///
        /// Frame formats (from GPATS/SRC/TSTYAHAB.C):
        ///   C1/D1  Comm test:           1 byte  [CMD]
        ///   C6/C8  Read ADC/R2D:        3 bytes [CMD][ADDR_HI][ADDR_LO]          (16-bit addr)
        ///   C2/D2  Read memory:         4 bytes [CMD][ADDR_HI][ADDR_LO][ADDR_B2] (20-bit addr)
        ///   C4/D4  Read I/O:            4 bytes [CMD][ADDR_HI][ADDR_LO][ADDR_B2] (20-bit addr)
        ///   C3/D3  Write memory:        6 bytes [CMD][ADDR_HI][ADDR_LO][ADDR_B2][VAL_HI][VAL_LO]
        ///   C5/D5  Write I/O:           6 bytes [CMD][ADDR_HI][ADDR_LO][ADDR_B2][VAL_HI][VAL_LO]
        ///   C7     Write DAC (special): 5 bytes [CMD][ADDR_HI][ADDR_LO][DATA_WORD_HI][DATA_WORD_LO]
        ///          DATA_WORD = (addr_bits_19_16 &lt;&lt; 12) | dac_12bit
        ///          dac_12bit = round((volts * 4096 / 20) + 2048), clamped [0, 4095]
        /// </summary>
        internal static byte[] BuildPayload(string command, string address, string value)
        {
            byte cmd      = ParseCmdByte(command);
            uint fullAddr = ParseHex32(address);

            // ── Comm test ────────────────────────────────────────────────────
            if (cmd == 0xC1 || cmd == 0xD1)
                return new byte[] { cmd };

            // ── DAC write C7 (special encoding) ──────────────────────────────
            if (cmd == 0xC7)
            {
                byte addrHi     = (byte)((fullAddr >> 8)  & 0xFF);
                byte addrLo     = (byte)( fullAddr         & 0xFF);
                byte addrNibble = (byte)((fullAddr >> 16)  & 0x0F);

                double volts  = ParseVoltageString(value);
                int    dacRaw = (int)Math.Round(volts * _dacResolution / _dacRange + _dacOffset);
                // Clamp to 12-bit range. &= 0x0FFF would silently wrap 4096→0, so clamp explicitly.
                dacRaw = Math.Max(0, Math.Min(0x0FFF, dacRaw));

                int dataWord = (addrNibble << 12) | dacRaw;
                MashaLogger.Log("YahabFunctions", "BuildPayload",
                    $"C7 DAC: addr=0x{fullAddr:X5} volts={volts} dacRaw=0x{dacRaw:X3} dataWord=0x{dataWord:X4}");
                return new byte[] { cmd, addrHi, addrLo, (byte)(dataWord >> 8), (byte)(dataWord & 0xFF) };
            }

            bool isWrite = (cmd % 2 == 1);
            bool is20Bit = (cmd == 0xC2 || cmd == 0xC3 || cmd == 0xC4 || cmd == 0xC5 ||
                            cmd == 0xD2 || cmd == 0xD3 || cmd == 0xD4 || cmd == 0xD5);

            byte[] addrBytes = is20Bit
                ? new byte[]
                  {
                      (byte)((fullAddr >> 16) & 0x0F),   // bits 19:16  (ADDR_B2 — first, per Igor protocol)
                      (byte)((fullAddr >> 8)  & 0xFF),   // bits 15:8
                      (byte)( fullAddr         & 0xFF)   // bits  7:0
                  }
                : new byte[]
                  {
                      (byte)((fullAddr >> 8) & 0xFF),
                      (byte)( fullAddr        & 0xFF)
                  };

            if (!isWrite)
            {
                var buf = new byte[1 + addrBytes.Length];
                buf[0] = cmd;
                Array.Copy(addrBytes, 0, buf, 1, addrBytes.Length);
                return buf;
            }
            else
            {
                byte[] valBytes = ParseHexBytes(value, 2);
                var buf = new byte[1 + addrBytes.Length + 2];
                buf[0] = cmd;
                Array.Copy(addrBytes, 0, buf, 1, addrBytes.Length);
                Array.Copy(valBytes,  0, buf, 1 + addrBytes.Length, 2);
                return buf;
            }
        }

        // ── Response parser ───────────────────────────────────────────────────

        /// <summary>
        /// Parse raw YAHAB response payload bytes and populate result.
        ///
        /// respBytes = raw payload returned by SendYahabCommand (null = timeout).
        ///
        /// Response payload formats:
        ///   Write echo:    [CMD][ADDR...]                    → Status="OK", Value=0
        ///   ADC read C6:   [CMD][ADDR_HI][ADDR_LO][D_HI][D_LO]
        ///                  → voltage = ((raw &amp; 0x0FFF) - 0x800) * 20.0 / 0x1000
        ///   Register read: [CMD][ADDR...][DATA_HI][DATA_LO] → Status="$XXXX", Value=raw
        ///   Comm test C1:  [CMD][00][00]                    → Status="OK"
        /// </summary>
        internal static void ParseServerResponse(
            byte[] respBytes, string command, YahabResult result, byte[] sentPayload)
        {
            if (respBytes == null)
            {
                result.Status = "ERR timeout";
                result.Value  = 0;
                return;
            }

            byte cmd     = ParseCmdByte(command);
            bool isWrite = (cmd % 2 == 1);
            bool isTest  = (cmd == 0xC1 || cmd == 0xD1);

            if (respBytes.Length == 0)
            {
                result.Status = "ERR empty_response";
                result.Value  = 0;
                return;
            }

            // ── Echo validation ──────────────────────────────────────────────
            // Rule 1: first byte of response must match the command byte sent.
            if (respBytes[0] != cmd)
            {
                MashaLogger.Log("YahabFunctions", "ParseResponse",
                    $"    ERR stale_echo: expected cmd=0x{cmd:X2} got 0x{respBytes[0]:X2}");
                result.Status = "ERR stale_echo";
                result.Value  = 0;
                return;
            }

            // Rule 2: for commands that include an address, echo bytes 1-2
            // must match the address we sent (ADDR_HI, ADDR_LO).
            if (sentPayload != null && sentPayload.Length >= 3 && respBytes.Length >= 3)
            {
                if (respBytes[1] != sentPayload[1] || respBytes[2] != sentPayload[2])
                {
                    MashaLogger.Log("YahabFunctions", "ParseResponse",
                        $"    ERR addr_mismatch: sent={sentPayload[1]:X2}{sentPayload[2]:X2}" +
                        $" echo={respBytes[1]:X2}{respBytes[2]:X2}");
                    result.Status = "ERR addr_mismatch";
                    result.Value  = 0;
                    return;
                }
            }

            if (isWrite || isTest)
            {
                result.Status = "OK";
                result.Value  = 0;
                return;
            }

            // Read commands: data is the last 2 bytes of the response payload.
            if (respBytes.Length < 3)
            {
                result.Status = "ERR short_response";
                result.Value  = 0;
                return;
            }

            int rawVal = (respBytes[respBytes.Length - 2] << 8) | respBytes[respBytes.Length - 1];

            if (cmd == 0xC6)
            {
                // ADC voltage — formula from GPATS/SRC/TSTYAHAB.C line 463
                int    adcRaw  = rawVal & 0x0FFF;
                double voltage = (adcRaw - _adcOffset) * _adcRange / _adcResolution;
                MashaLogger.Log("YahabFunctions", "ParseResponse",
                    $"    C6 ADC: adcRaw=0x{adcRaw:X3}({adcRaw}) → {voltage:F4}V");
                result.Status = "OK";
                result.Value  = voltage;
            }
            else if (cmd == 0xC8)
            {
                // R2D angle — formula from GPATS/SRC/TSTYAHAB.C line 576
                double degrees = (360.0 / 0xFFFF) * rawVal;
                MashaLogger.Log("YahabFunctions", "ParseResponse",
                    $"    C8 R2D: rawVal=0x{rawVal:X4} → {degrees:F3}°");
                result.Status = "OK";
                result.Value  = degrees;
            }
            else
            {
                // Register / memory read — return raw value as "$XXXX" hex string
                MashaLogger.Log("YahabFunctions", "ParseResponse",
                    $"    REG read: 0x{rawVal:X4} ({rawVal})");
                result.Status = "$" + rawVal.ToString("X4");
                result.Value  = rawVal;
            }
        }

        // ── Mask application ──────────────────────────────────────────────────

        /// <summary>
        /// For register/memory read commands (C4/D4, C2/D2), the third OTM
        /// parameter is a bitmask, not data to write.
        /// Original C code (GPATS/SRC/TSTYAHAB.C line 366):
        ///   result = (DBL) ( word_data &amp; data_mask );
        /// Apply the mask here so only the meaningful bits are stored in result.
        /// </summary>
        internal static void ApplyMaskIfRegisterRead(
            byte cmdByte, bool isWrite, string value, YahabResult result)
        {
            if (isWrite) return;
            if (cmdByte != 0xC4 && cmdByte != 0xD4 &&
                cmdByte != 0xC2 && cmdByte != 0xD2) return;
            if (result.Status == null || result.Status.StartsWith("ERR")) return;

            // Parse the mask; "-" or invalid → 0xFFFF (all bits, no masking)
            uint mask = 0xFFFF;
            if (!string.IsNullOrEmpty(value) && value.Trim() != "-")
            {
                try { mask = ParseHex32(value) & 0xFFFF; }
                catch { /* keep 0xFFFF */ }
            }

            int raw    = (int)result.Value;
            int masked = raw & (int)mask;
            MashaLogger.Log("YahabFunctions", "ApplyMask",
                $"    mask 0x{mask:X4}: raw=0x{raw:X4} → masked=0x{masked:X4}");
            result.Value = masked;
            // Format: no leading zeros (matches TXT file format "$39", "$C6").
            // Exception: zero → "$0000" (matches TXT format "$0000").
            result.Status = "$" + (masked == 0 ? "0000" : masked.ToString("X"));
        }

        // ── Byte / hex utilities ──────────────────────────────────────────────

        /// <summary>Parse "$00C6" or "C6" → 0xC6 (low byte only).</summary>
        internal static byte ParseCmdByte(string cmd)
        {
            string clean = cmd.Replace("$", "").Replace("0x", "").TrimStart('0');
            if (clean.Length == 0) clean = "0";
            return Convert.ToByte(clean, 16);
        }

        /// <summary>
        /// Parse a C7 DAC voltage value → double.
        /// Accepts "9V", "-9V", "0V" (with V suffix) and plain numbers "0", "9", "-10".
        /// Throws FormatException if the string is neither.
        /// </summary>
        internal static double ParseVoltageString(string value)
        {
            string t = value.Trim();

            if (t.EndsWith("V", StringComparison.OrdinalIgnoreCase))
            {
                string numStr = t.Substring(0, t.Length - 1).Trim();
                if (double.TryParse(numStr, System.Globalization.NumberStyles.Any,
                                    System.Globalization.CultureInfo.InvariantCulture, out double volts))
                    return volts;
            }

            if (double.TryParse(t, System.Globalization.NumberStyles.Any,
                                System.Globalization.CultureInfo.InvariantCulture, out double plain))
                return plain;

            throw new FormatException(
                $"C7 value must be a voltage like '9V' or '-9V', got: '{value}'");
        }

        /// <summary>Parse hex address up to 32 bits: "$2F3FB" → 0x2F3FB.</summary>
        internal static uint ParseHex32(string hex)
        {
            string clean = hex.Replace("$", "").Replace("0x", "").TrimStart('0');
            if (clean.Length == 0) clean = "0";
            return Convert.ToUInt32(clean, 16);
        }

        /// <summary>Parse "$4008" → [0x40, 0x08] (big-endian, padded to nBytes).</summary>
        private static byte[] ParseHexBytes(string hex, int nBytes)
        {
            string clean = hex.Replace("$", "").Replace("0x", "").PadLeft(nBytes * 2, '0');
            if (clean.Length > nBytes * 2) clean = clean.Substring(clean.Length - nBytes * 2);
            var result = new byte[nBytes];
            for (int i = 0; i < nBytes; i++)
                result[i] = Convert.ToByte(clean.Substring(i * 2, 2), 16);
            return result;
        }

        internal static string BytesToHex(byte[] bytes)
            => string.Join(" ", Array.ConvertAll(bytes, b => b.ToString("X2")));

        internal static byte[] HexToBytes(string hex)
        {
            if (string.IsNullOrWhiteSpace(hex)) return new byte[0];
            var parts = hex.Trim().Split(new[] { ' ' }, StringSplitOptions.RemoveEmptyEntries);
            var result = new byte[parts.Length];
            for (int i = 0; i < parts.Length; i++)
                result[i] = Convert.ToByte(parts[i], 16);
            return result;
        }

        // ── Config.ini reader ─────────────────────────────────────────────────

        private static string ReadIni(string path, string section, string key, string defaultValue)
        {
            if (!File.Exists(path)) return defaultValue;
            bool inSection = false;
            foreach (var line in File.ReadAllLines(path))
            {
                string t = line.Trim();
                if (t.StartsWith("[") && t.EndsWith("]"))
                    inSection = t.Equals($"[{section}]", StringComparison.OrdinalIgnoreCase);
                else if (inSection)
                {
                    int eq = t.IndexOf('=');
                    if (eq > 0 && t.Substring(0, eq).Trim().Equals(key, StringComparison.OrdinalIgnoreCase))
                        return t.Substring(eq + 1).Trim();
                }
            }
            return defaultValue;
        }
    }
}
