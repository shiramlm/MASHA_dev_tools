using System;

namespace MASHA_Wrapper
{
    /// <summary>
    /// Matrix driver - translates logical pin names to physical card:relay pairs
    /// and controls the relay matrix hardware.
    /// </summary>
    public class MatrixDriver
    {
        private readonly PinMapping _pinMapping;

        public MatrixDriver(string configPath)
        {
            _pinMapping = new PinMapping(configPath);
        }

        /// <summary>
        /// Connects the matrix with specified parameters
        /// </summary>
        /// <param name="output">Output device (DMM/SCOPE)</param>
        /// <param name="pin1">First pin (e.g., "A-J1/25")</param>
        /// <param name="pin2">Second pin (e.g., "A-J8/C;D")</param>
        /// <param name="pullUp">Pull-up resistor state</param>
        /// <param name="pullDown">Pull-down resistor state</param>
        /// <param name="reversePolarity">Reverse polarity state</param>
        /// <returns>True if successful, false otherwise</returns>
        public bool ConnectMatrix(
            OutputDevice output,
            string pin1,
            string pin2,
            SwitchState pullUp,
            SwitchState pullDown,
            SwitchState reversePolarity)
        {
            var pinInfo1 = _pinMapping.GetPinInfo(pin1);
            var pinInfo2 = _pinMapping.GetPinInfo(pin2);

            if (pinInfo1 == null || pinInfo2 == null)
                return false;

            // TODO: Call actual relay hardware driver
            // RelayDriver.SetRelay(pinInfo1.Card, pinInfo1.Relay, true);
            // RelayDriver.SetRelay(pinInfo2.Card, pinInfo2.Relay, true);

            return true;
        }

        /// <summary>
        /// Resolve a logical pin name to its physical Card:Relay pair.
        /// </summary>
        public PinInfo GetPinInfo(string pinName)
        {
            return _pinMapping.GetPinInfo(pinName);
        }

        /// <summary>
        /// Disconnects the matrix for specified pins
        /// </summary>
        /// <param name="pin1">First pin (e.g., "A-J1/25")</param>
        /// <param name="pin2">Second pin (e.g., "A-J8/C;D")</param>
        /// <returns>True if successful, false otherwise</returns>
        public bool DisconnectMatrix(string pin1, string pin2)
        {
            var pinInfo1 = _pinMapping.GetPinInfo(pin1);
            var pinInfo2 = _pinMapping.GetPinInfo(pin2);

            if (pinInfo1 == null || pinInfo2 == null)
                return false;

            // TODO: Call actual relay hardware driver
            // RelayDriver.SetRelay(pinInfo1.Card, pinInfo1.Relay, false);
            // RelayDriver.SetRelay(pinInfo2.Card, pinInfo2.Relay, false);

            return true;
        }
    }
}
