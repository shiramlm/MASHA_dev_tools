namespace MASHA_Wrapper
{
    /// <summary>
    /// Digital I/O functions.
    /// Controls digital signal writing and reading via relay card.
    /// </summary>
    public class DigitalFunctions
    {
        /// <summary>
        /// Write a digital value (0 or 1) to a pin.
        /// Pin is resolved via PinMapping (Config.ini) to a Card:Relay pair.
        /// </summary>
        /// <param name="pin">Pin name (e.g., "A-J5/96", "SET A")</param>
        /// <param name="value">Value to write: "0" = OFF, "1" = ON</param>
        /// <param name="bitCount">Number of bits (always 1 in legacy data)</param>
        public void WR_DIGITAL(string pin, string value, string bitCount="1")
        {
            MashaLogger.Log("DigitalFunctions", "WR_DIGITAL", $"pin={pin}, bitCount={bitCount}, value={value}");
            // TODO: Implement when relay card driver is available
        }

        /// <summary>
        /// Read a digital value from a pin.
        /// Inverse of WR_DIGITAL - reads current state of digital I/O.
        /// </summary>
        /// <param name="pin">Pin name (e.g., "A-J5/96")</param>
        /// <param name="bitCount">Number of bits to read</param>
        /// <param name="param3">Additional parameter</param>
        /// <param name="result">Read value returned via out parameter</param>
        public void RD_DIGITAL(string pin, string bitCount, string param3, out double result)
        {
            MashaLogger.Log("DigitalFunctions", "RD_DIGITAL", $"pin={pin}, bitCount={bitCount}, param3={param3}");
            // TODO: Implement digital read from relay card
            result = 0;
        }

        /// <summary>
        /// Read RI-01 relay card state/status.
        /// </summary>
        /// <param name="result">Relay card status returned via out parameter</param>
        public void RI_01_RD(out double result)
        {
            MashaLogger.Log("DigitalFunctions", "RI_01_RD");
            // TODO: Implement RI-01 relay card status read
            result = 0;
        }
    }
}
