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
    }
}
