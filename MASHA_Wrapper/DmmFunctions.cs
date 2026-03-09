using System;
using System.Globalization;
using System.Threading;
using BK5490C_DMM_Driver;

namespace MASHA_Wrapper
{
    /// <summary>
    /// DMM (Digital Multimeter) control functions.
    /// Wraps BK5490C DMM driver operations.
    /// Legacy modes: VDC, VAC, R-2-WIRES, R-4-WIRES, IDC, IAC, FREQ, CONT
    /// </summary>
    public class DmmFunctions
    {
        /// <summary>
        /// Setup the DMM measurement mode.
        /// Stores mode for subsequent DMM_READ calls.
        /// </summary>
        /// <param name="mode">Measurement mode: VDC, VAC, R-2-WIRES, R-4-WIRES, IDC, IAC, FREQ, CONT</param>
        /// <param name="range">Measurement range: AUTO-DMM or specific range value</param>
        /// <param name="resolution">Resolution: MID, HIGH, LOW (maps to NPLC 10, 100, 1)</param>
        public void DMM_SETUP(string mode, string range, string resolution)
        {
            try
            {
                MashaLogger.Log("DmmFunctions", "DMM_SETUP", $"mode={mode}, range={range}, resolution={resolution}");

                // Parse range
                double? parsedRange = null;
                if (!string.IsNullOrEmpty(range) &&
                    !range.Equals("AUTO-DMM", StringComparison.OrdinalIgnoreCase) &&
                    !range.Equals("AUTO", StringComparison.OrdinalIgnoreCase))
                {
                    parsedRange = ParseRange(range);
                }

                // Set resolution via NPLC if supported
                var dmm = HardwareManager.GetDmm();
                // Store mode for DMM_READ
                HardwareManager.SetDmmMode(mode.ToUpperInvariant(), parsedRange);
            }
            catch (Exception ex)
            {
                MashaLogger.Log("DmmFunctions", "DMM_SETUP", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Read a measurement from the DMM using the mode set by DMM_SETUP.
        /// </summary>
        public double DMM_READ()
        {
            try
            {
                var dmm = HardwareManager.GetDmm();
                double? range = HardwareManager.GetDmmRange();
                string mode = HardwareManager.GetDmmMode();
                double result = 0.0;

                int settleDelay = HardwareManager.GetDmmSettleDelay();
                if (settleDelay > 0)
                    Thread.Sleep(settleDelay);

                switch (mode)
                {
                    case "R-2-WIRES":
                        result = dmm.MeasureResistance(range);
                        break;
                    case "R-4-WIRES":
                        result = dmm.MeasureFourWireResistance(range);
                        break;
                    case "VDC":
                        result = dmm.MeasureDcVoltage(range);
                        break;
                    case "VAC":
                        result = dmm.MeasureAcVoltage(range);
                        break;
                    case "IDC":
                        result = dmm.MeasureDcCurrent(range);
                        break;
                    case "IAC":
                        result = dmm.MeasureAcCurrent(range);
                        break;
                    case "FREQ":
                        result = dmm.MeasureFrequency(range);
                        break;
                    case "CONT":
                        result = dmm.MeasureContinuity();
                        break;
                    default:
                        MashaLogger.Log("DmmFunctions", "DMM_READ", $"Unknown mode '{mode}', using DC voltage");
                        result = dmm.MeasureDcVoltage(range);
                        break;
                }

                MashaLogger.Log("DmmFunctions", "DMM_READ", $"mode={mode}, result={result}");
                return result;
            }
            catch (Exception ex)
            {
                MashaLogger.Log("DmmFunctions", "DMM_READ", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Parse legacy range strings like "100K", "10M", "1" to double values.
        /// </summary>
        private static double? ParseRange(string range)
        {
            if (string.IsNullOrEmpty(range))
                return null;

            range = range.Trim().ToUpperInvariant();

            double multiplier = 1.0;
            string numPart = range;

            if (range.EndsWith("K"))
            {
                multiplier = 1e3;
                numPart = range.Substring(0, range.Length - 1);
            }
            else if (range.EndsWith("M"))
            {
                multiplier = 1e6;
                numPart = range.Substring(0, range.Length - 1);
            }
            else if (range.EndsWith("G"))
            {
                multiplier = 1e9;
                numPart = range.Substring(0, range.Length - 1);
            }

            double value;
            if (double.TryParse(numPart, NumberStyles.Float, CultureInfo.InvariantCulture, out value))
                return value * multiplier;

            return null;
        }

        /// <summary>
        /// Map resolution name to NPLC value.
        /// LOW=1 (fast), MID=10 (balanced), HIGH=100 (accurate).
        /// </summary>
        private static string ResolutionToNplc(string resolution)
        {
            if (string.IsNullOrEmpty(resolution))
                return null;

            switch (resolution.ToUpperInvariant())
            {
                case "LOW": return "1";
                case "MID": return "10";
                case "HIGH": return "100";
                default: return null;
            }
        }

        /// <summary>
        /// Build SCPI NPLC command for the given measurement mode.
        /// </summary>
        private static string GetNplcCommand(string mode, string nplc)
        {
            switch (mode)
            {
                case "VDC": return "SENS:VOLT:DC:NPLC " + nplc;
                case "VAC": return "SENS:VOLT:AC:NPLC " + nplc;
                case "R-2-WIRES": return "SENS:RES:NPLC " + nplc;
                case "R-4-WIRES": return "SENS:FRES:NPLC " + nplc;
                case "IDC": return "SENS:CURR:DC:NPLC " + nplc;
                case "IAC": return "SENS:CURR:AC:NPLC " + nplc;
                default: return null;
            }
        }
    }
}
