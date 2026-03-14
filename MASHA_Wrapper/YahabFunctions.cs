using System;

namespace MASHA_Wrapper
{
    /// <summary>
    /// YAHAB card communication functions.
    /// Handles read/write operations to the YAHAB hardware via address/data registers.
    /// </summary>
    public class YahabFunctions
    {
        private static readonly Random _rng = new Random();

        /// <summary>
        /// Write or read from YAHAB card register.
        /// Used for DAC control, A/D reading, and general register access.
        /// Returns the register value (for read operations).
        /// OTM wires the return value to the target variable (MEASURE-1, MEASURED, etc.) via StepVariablesOut.
        /// </summary>
        /// <param name="command">Command register address: e.g., $00C7 (write), $00C6 (read)</param>
        /// <param name="address">Target register/data address: e.g., $1FCFE, $4079</param>
        /// <param name="value">Value to write (e.g., -9V, 3V, $0100) or '-' for read</param>
        /// <returns>Register value read (0.0 for write operations)</returns>
        public double TST_YAHAB(string command, string address, string value, string direction)
        {
            MashaLogger.Log("YahabFunctions", "TST_YAHAB", $"command={command}, address={address}, value={value}, direction={direction}");
            // TODO: Send command to YAHAB card via communication driver
            // Mock: random double between 0.0 and 2.0
            return _rng.NextDouble() * 2.0;
        }
    }
}
