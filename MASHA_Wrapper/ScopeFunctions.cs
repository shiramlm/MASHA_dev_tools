using System;
using System.Globalization;
using System.Threading;

namespace MASHA_Wrapper
{
    /// <summary>
    /// Oscilloscope control functions.
    /// Wraps BK2565 scope driver operations for OTM.
    /// </summary>
    public class ScopeFunctions
    {
        /// <summary>
        /// Setup oscilloscope channel configuration.
        /// CHK code 339, 4 params, 14 uses.
        /// </summary>
        /// <param name="channel">Scope channel: SCOP-CH1, SCOP-CH2, SCP-CH1</param>
        /// <param name="voltageRange">Voltage range (V/div): 8V, 16V, 40V, 40</param>
        /// <param name="timeBase">Time base (s/div): 50usec, 5msec, 1 SEC, 0.06</param>
        /// <param name="coupling">Coupling mode: DC, AC, 0 (=DC), 1005 (=DC fallback)</param>
        public void SCOP_SETUP(string channel, string voltageRange, string timeBase, string coupling)
        {
            try
            {
                MashaLogger.Log("ScopeFunctions", "SCOP_SETUP", $"channel={channel}, voltageRange={voltageRange}, timeBase={timeBase}, coupling={coupling}");

                var scope = HardwareManager.GetScope();
                int ch = ParseChannel(channel);

                // Enable channel
                scope.SetChannelEnabled(ch, true);

                // Set voltage scale (V/div)
                double voltsPerDiv = ParseVoltage(voltageRange);
                scope.SetChannelScale(ch, voltsPerDiv);

                // Set timebase (s/div)
                double secondsPerDiv = ParseTimeBase(timeBase);
                scope.SetTimebase(secondsPerDiv);

                // Set coupling
                string couplingMode = ParseCoupling(coupling);
                scope.SetChannelCoupling(ch, couplingMode);

                MashaLogger.Log("ScopeFunctions", "SCOP_SETUP", $"CH{ch}: {voltsPerDiv}V/div, {secondsPerDiv}s/div, {couplingMode}");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("ScopeFunctions", "SCOP_SETUP", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Read a measurement from the oscilloscope.
        /// CHK code 340, 4 params, 26 uses.
        /// Legacy name: SCOP-READ.
        /// </summary>
        /// <param name="channel">Scope channel: SCOP-CH1, SCP-CH1</param>
        /// <param name="measureType">Measurement type: FREQ, PWID, NWID, TIME, DUTY, VTOP, VBASE, VRMS</param>
        /// <param name="threshold">Threshold/level (unused by driver, legacy param)</param>
        /// <param name="edge">Edge/slope (unused by driver, legacy param)</param>
        public double SCOP_READ(string channel, string measureType, string threshold, string edge)
        {
            try
            {
                MashaLogger.Log("ScopeFunctions", "SCOP_READ", $"channel={channel}, measureType={measureType}, threshold={threshold}, edge={edge}");

                var scope = HardwareManager.GetScope();
                int ch = ParseChannel(channel);
                double result;

                string type = (measureType ?? "").Trim().ToUpperInvariant();
                switch (type)
                {
                    case "FREQ":
                        result = scope.MeasureFrequency(ch);
                        break;
                    case "PWID":
                        result = scope.MeasurePulseWidthPOS(ch, 0);
                        break;
                    case "NWID":
                        result = scope.MeasurePulseWidthNEG(ch, 0);
                        break;
                    case "TIME":
                    case "PER":
                        result = scope.MeasurePeriod(ch, "PER");
                        break;
                    case "DUTY":
                        result = scope.MeasureDUTYPOS(ch, 0);
                        break;
                    case "VTOP":
                        result = scope.MeasureVTOP(ch, 0);
                        break;
                    case "VBASE":
                        result = scope.MeasureVBASE(ch, 0);
                        break;
                    case "VRMS":
                    case "RMS":
                        result = scope.MeasureVRMS(ch);
                        break;
                    default:
                        MashaLogger.Log("ScopeFunctions", "SCOP_READ", $"Unknown measureType '{measureType}', using frequency");
                        result = scope.MeasureFrequency(ch);
                        break;
                }

                MashaLogger.Log("ScopeFunctions", "SCOP_READ", $"type={type}, result={result}");
                return result;
            }
            catch (Exception ex)
            {
                MashaLogger.Log("ScopeFunctions", "SCOP_READ", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Start/trigger oscilloscope acquisition.
        /// CHK code 341, 3 params, 9 uses.
        /// Legacy name: START-SCOP.
        /// </summary>
        /// <param name="channel">Scope channel: SCOP-CH1</param>
        /// <param name="triggerLevel">Trigger level: -4, -3, 1, 2V, 3</param>
        /// <param name="triggerSlope">Trigger slope: POSITIVE, NEGATIVE, 0 (=POSITIVE)</param>
        public void START_SCOP(string channel, string triggerLevel, string triggerSlope)
        {
            try
            {
                MashaLogger.Log("ScopeFunctions", "START_SCOP", $"channel={channel}, triggerLevel={triggerLevel}, triggerSlope={triggerSlope}");

                var scope = HardwareManager.GetScope();

                // Parse channel (may be empty in test 102)
                int ch = 1;
                if (!string.IsNullOrWhiteSpace(channel))
                    ch = ParseChannel(channel);

                // Set trigger source (raw SCPI - not in driver API)
                scope.Write($"TRIGger:SLOPe:SOURce C{ch}");

                // Set trigger level
                if (!string.IsNullOrWhiteSpace(triggerLevel))
                {
                    double level = ParseVoltage(triggerLevel);
                    string levelStr = level.ToString("E6", System.Globalization.CultureInfo.InvariantCulture);
                    scope.Write($"TRIGger:SLOPe:LEVel {levelStr}");
                }

                // Set trigger slope (raw SCPI - not in driver API)
                string slope = ParseSlope(triggerSlope);
                scope.Write($"TRIGger:SLOPe:SLOPe {slope}");

                // Set normal trigger mode and run
                scope.SetTriggerMode("NORMAL");
                scope.Run();

                MashaLogger.Log("ScopeFunctions", "START_SCOP", $"Trigger set: CH{ch}, slope={slope}, running");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("ScopeFunctions", "START_SCOP", $"ERROR: {ex.Message}");
                throw;
            }
        }

        #region Parameter Parsing Helpers

        /// <summary>
        /// Parse channel string to channel number.
        /// SCOP-CH1 → 1, SCOP-CH2 → 2, SCP-CH1 → 1
        /// </summary>
        private static int ParseChannel(string channel)
        {
            if (string.IsNullOrWhiteSpace(channel))
                return 1;

            string upper = channel.Trim().ToUpperInvariant();

            // Extract last character as channel number
            // Handles: SCOP-CH1, SCOP-CH2, SCP-CH1
            if (upper.Length > 0 && char.IsDigit(upper[upper.Length - 1]))
                return upper[upper.Length - 1] - '0';

            return 1; // default to channel 1
        }

        /// <summary>
        /// Parse voltage string: "8V" → 8.0, "40V" → 40.0, "40" → 40.0, "-2V" → -2.0
        /// </summary>
        private static double ParseVoltage(string voltage)
        {
            if (string.IsNullOrWhiteSpace(voltage))
                return 1.0;

            string trimmed = voltage.Trim().ToUpperInvariant();

            // Strip "V" suffix
            if (trimmed.EndsWith("V"))
                trimmed = trimmed.Substring(0, trimmed.Length - 1).Trim();

            double value;
            if (double.TryParse(trimmed, NumberStyles.Float, CultureInfo.InvariantCulture, out value))
                return value;

            return 1.0;
        }

        /// <summary>
        /// Parse time base string to seconds per division.
        /// Formats: "50usec" → 0.00005, "5msec" → 0.005, "100usec" → 0.0001,
        ///          "1 SEC" → 1.0, "20 SEC" → 20.0, "0.06" → 0.06, "0.005" → 0.005
        /// </summary>
        private static double ParseTimeBase(string timeBase)
        {
            if (string.IsNullOrWhiteSpace(timeBase))
                return 0.001; // default 1ms/div

            string trimmed = timeBase.Trim().ToUpperInvariant();

            // Handle "N SEC" format (e.g., "1 SEC", "20 SEC", "40 SEC")
            if (trimmed.EndsWith("SEC"))
            {
                string numPart = trimmed.Substring(0, trimmed.Length - 3).Trim();
                double secValue;
                if (double.TryParse(numPart, NumberStyles.Float, CultureInfo.InvariantCulture, out secValue))
                    return secValue;
            }

            // Handle "Nmsec" format (e.g., "5msec")
            if (trimmed.EndsWith("MSEC"))
            {
                string numPart = trimmed.Substring(0, trimmed.Length - 4).Trim();
                double msValue;
                if (double.TryParse(numPart, NumberStyles.Float, CultureInfo.InvariantCulture, out msValue))
                    return msValue / 1000.0;
            }

            // Handle "Nusec" format (e.g., "50usec", "100usec")
            if (trimmed.EndsWith("USEC"))
            {
                string numPart = trimmed.Substring(0, trimmed.Length - 4).Trim();
                double usValue;
                if (double.TryParse(numPart, NumberStyles.Float, CultureInfo.InvariantCulture, out usValue))
                    return usValue / 1000000.0;
            }

            // Plain numeric (already in seconds)
            double plainValue;
            if (double.TryParse(trimmed, NumberStyles.Float, CultureInfo.InvariantCulture, out plainValue))
                return plainValue;

            return 0.001; // fallback
        }

        /// <summary>
        /// Parse coupling string.
        /// DC → DC, AC → AC, "0" → DC, "1005" → DC (unknown legacy, logged)
        /// </summary>
        private static string ParseCoupling(string coupling)
        {
            if (string.IsNullOrWhiteSpace(coupling))
                return "DC";

            string trimmed = coupling.Trim().ToUpperInvariant();

            if (trimmed == "AC")
                return "AC";
            if (trimmed == "DC")
                return "DC";
            if (trimmed == "GND")
                return "GND";
            if (trimmed == "0")
                return "DC";

            // Unknown legacy code (e.g., "1005")
            MashaLogger.Log("ScopeFunctions", "ParseCoupling", $"Unknown coupling '{coupling}', defaulting to DC");
            return "DC";
        }

        /// <summary>
        /// Parse slope string: POSITIVE → POS, NEGATIVE → NEG, "0" → POS
        /// </summary>
        private static string ParseSlope(string slope)
        {
            if (string.IsNullOrWhiteSpace(slope))
                return "POS";

            string trimmed = slope.Trim().ToUpperInvariant();

            if (trimmed.StartsWith("POS"))
                return "POS";
            if (trimmed.StartsWith("NEG"))
                return "NEG";
            if (trimmed == "0")
                return "POS";

            return "POS"; // default
        }

        #endregion
    }
}
