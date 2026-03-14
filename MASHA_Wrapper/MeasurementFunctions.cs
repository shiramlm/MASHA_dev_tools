using System;
using System.Globalization;

namespace MASHA_Wrapper
{
    /// <summary>
    /// Measurement comparison and storage functions.
    /// Used for validating test results against expected values with tolerances.
    /// These are pure math functions - no hardware access needed.
    /// </summary>
    public class MeasurementFunctions
    {
        /// <summary>
        /// Compare a measured parameter against an expected value with tolerance.
        /// OTM resolves variable names (e.g., MEASURED) to numeric values before calling.
        ///
        /// Example: comp_param("0.85", "TOL ±", "0.65", "1.2", out pass)
        ///   → expected=0.85, tolerance=0.65, measured=1.2
        ///   → range: [0.2, 1.5]
        ///   → 0.2 &lt;= 1.2 &lt;= 1.5 → pass = true
        /// </summary>
        /// <param name="expected">Expected center value as string (e.g., "0.85", "-4.5")</param>
        /// <param name="toleranceType">Tolerance type: "TOL ±" or "TOL +/-" for symmetric</param>
        /// <param name="tolerance">Tolerance half-width as string (e.g., "0.65")</param>
        /// <param name="measured">Measured value as string (OTM resolves variable to value)</param>
        /// <param name="pass">True if measured is within [expected-tolerance, expected+tolerance]</param>
        public void comp_param(string expected, string toleranceType, string tolerance, string measured, out bool pass)
        {
            double exp = ParseDouble(expected);
            double tol = ParseDouble(tolerance);
            double meas = ParseDouble(measured);

            double lower = exp - tol;
            double upper = exp + tol;
            pass = (meas >= lower && meas <= upper);

            MashaLogger.Log("MeasurementFunctions", "comp_param",
                $"expected={exp}, tolerance=±{tol}, measured={meas}, range=[{lower},{upper}], pass={pass}");
        }

        /// <summary>
        /// Test/assert a measured value against an expected value with tolerance string.
        /// The expectedWithTolerance format varies: "4.5+/-0.13V", "0.5±0.05", etc.
        ///
        /// Similar to comp_param but the tolerance is embedded in a single string.
        /// </summary>
        /// <param name="variable">Measured value as string (OTM resolves variable to value)</param>
        /// <param name="expectedWithTolerance">Expected value with tolerance: e.g., "4.5+/-0.13V"</param>
        /// <param name="pass">True if test passes</param>
        public void tst(string variable, string expectedWithTolerance, out bool pass)
        {
            double meas = ParseDouble(variable);

            // Try to parse "expected+/-tolerance" or "expected±tolerance"
            double exp = 0, tol = 0;
            bool parsed = false;

            // Try splitting on "+/-" or "±"
            string[] separators = { "+/-", "±", "+-" };
            foreach (var sep in separators)
            {
                int idx = expectedWithTolerance.IndexOf(sep, StringComparison.Ordinal);
                if (idx >= 0)
                {
                    string expPart = expectedWithTolerance.Substring(0, idx).Trim();
                    string tolPart = expectedWithTolerance.Substring(idx + sep.Length).Trim();
                    // Remove trailing unit (V, A, OHM, etc.)
                    tolPart = StripUnit(tolPart);
                    exp = ParseDouble(expPart);
                    tol = Math.Abs(ParseDouble(tolPart));
                    parsed = true;
                    break;
                }
            }

            if (!parsed)
            {
                // No tolerance separator found - exact match
                exp = ParseDouble(StripUnit(expectedWithTolerance));
                tol = 0;
            }

            double lower = exp - tol;
            double upper = exp + tol;
            pass = (meas >= lower && meas <= upper);

            MashaLogger.Log("MeasurementFunctions", "tst",
                $"measured={meas}, expected={exp}, tolerance=±{tol}, range=[{lower},{upper}], pass={pass}");
        }

        /// <summary>
        /// Store a measurement result in a named variable.
        /// OTM handles variable storage via StepVariablesOut - this function
        /// reads the current value from the device and returns it.
        /// </summary>
        /// <param name="device">Source device: e.g., dmm-1</param>
        /// <param name="channel">Channel number</param>
        /// <param name="index">Index</param>
        /// <param name="variableName">Variable name to store result: e.g., OFFSET1</param>
        public void store_mes(string device, string channel, string index, string variableName)
        {
            MashaLogger.Log("MeasurementFunctions", "store_mes", $"device={device}, channel={channel}, index={index}, variableName={variableName}");
            // TODO: Read from device and store in OTM variable
        }

        /// <summary>
        /// Connect pins and read measured value in one operation.
        /// </summary>
        /// <param name="device">Measurement device (e.g., dmm-1)</param>
        /// <param name="pin1">First pin</param>
        /// <param name="pin2">Second pin</param>
        /// <param name="result">Measured value returned via out parameter</param>
        public void CON_READ(string device, string pin1, string pin2, out double result)
        {
            MashaLogger.Log("MeasurementFunctions", "CON_READ", $"device={device}, pin1={pin1}, pin2={pin2}");
            // TODO: Connect pins via matrix, read measurement, disconnect
            result = 0;
        }

        /// <summary>
        /// Compare two measurement readings.
        /// </summary>
        /// <param name="result">Comparison result returned via out parameter</param>
        public void COMPARE_RD(out double result)
        {
            MashaLogger.Log("MeasurementFunctions", "COMPARE_RD");
            // TODO: Compare stored measurements
            result = 0;
        }

        /// <summary>
        /// Parse a string to double, handling various formats.
        /// </summary>
        private static double ParseDouble(string s)
        {
            if (string.IsNullOrWhiteSpace(s))
                return 0;

            s = s.Trim();

            // Handle hex values ($xxxx)
            if (s.StartsWith("$"))
            {
                if (int.TryParse(s.Substring(1), NumberStyles.HexNumber, CultureInfo.InvariantCulture, out int hexVal))
                    return hexVal;
            }

            // Try standard double parse
            if (double.TryParse(s, NumberStyles.Float | NumberStyles.AllowLeadingSign, CultureInfo.InvariantCulture, out double val))
                return val;

            // Strip trailing units and try again
            string stripped = StripUnit(s);
            if (stripped != s && double.TryParse(stripped, NumberStyles.Float | NumberStyles.AllowLeadingSign, CultureInfo.InvariantCulture, out val))
                return val;

            return 0;
        }

        /// <summary>
        /// Strip trailing unit from a value string (e.g., "5V" → "5", "0.5OHM" → "0.5").
        /// </summary>
        private static string StripUnit(string s)
        {
            if (string.IsNullOrEmpty(s))
                return s;

            // Remove common trailing units
            string[] units = { "VRMS", "VDC", "VAC", "OHM", "AMP", "HZ", "SEC", "MSEC", "V", "A" };
            string upper = s.ToUpperInvariant().Trim();
            foreach (var unit in units)
            {
                if (upper.EndsWith(unit))
                {
                    return s.Substring(0, s.Length - unit.Length).Trim();
                }
            }
            return s;
        }
    }
}
