using System;

namespace MASHA_Wrapper
{
    /// <summary>
    /// Measurement comparison and storage functions.
    /// Used for validating test results against expected values with tolerances.
    /// </summary>
    public class MeasurementFunctions
    {
        /// <summary>
        /// Compare a measured parameter against an expected value with tolerance.
        /// </summary>
        /// <param name="expected">Expected value: e.g., -4.5, 3.5</param>
        /// <param name="toleranceType">Tolerance type: "TOL +/-" for symmetric tolerance</param>
        /// <param name="tolerance">Tolerance value: e.g., 0.13, 0.5</param>
        /// <param name="measured">Measured value variable name or actual value</param>
        /// <param name="pass">True if measured value is within tolerance</param>
        public void comp_param(string expected, string toleranceType, string tolerance, string measured, out bool pass)
        {
            MashaLogger.Log("MeasurementFunctions", "comp_param", $"expected={expected}, toleranceType={toleranceType}, tolerance={tolerance}, measured={measured}");
            // TODO: Parse expected and measured, check if within tolerance range
            pass = true;
        }

        /// <summary>
        /// Test/assert a measured value against expected value with tolerance string.
        /// </summary>
        /// <param name="variable">Variable name containing the measured value: e.g., MEASURED</param>
        /// <param name="expectedWithTolerance">Expected value with tolerance: e.g., 4.5+/-0.13V</param>
        /// <param name="pass">True if test passes</param>
        public void tst(string variable, string expectedWithTolerance, out bool pass)
        {
            MashaLogger.Log("MeasurementFunctions", "tst", $"variable={variable}, expectedWithTolerance={expectedWithTolerance}");
            // TODO: Parse tolerance string and compare
            pass = true;
        }

        /// <summary>
        /// Store a measurement result in a named variable.
        /// </summary>
        /// <param name="device">Source device: e.g., dmm-1</param>
        /// <param name="channel">Channel number</param>
        /// <param name="index">Index</param>
        /// <param name="variableName">Variable name to store result: e.g., OFFSET1</param>
        public void store_mes(string device, string channel, string index, string variableName)
        {
            MashaLogger.Log("MeasurementFunctions", "store_mes", $"device={device}, channel={channel}, index={index}, variableName={variableName}");
            // TODO: Read from device and store in variable
        }
    }
}
