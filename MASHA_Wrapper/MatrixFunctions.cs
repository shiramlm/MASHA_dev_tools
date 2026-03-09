using System;

namespace MASHA_Wrapper
{
    /// <summary>
    /// Matrix relay switching functions.
    /// Controls the connection matrix for routing signals between test equipment and UUT pins.
    /// </summary>
    public class MatrixFunctions
    {
        /// <summary>
        /// Connect two pins through the matrix using a specified device.
        /// </summary>
        /// <param name="device">Device name: DMM-1, SCOPE, etc.</param>
        /// <param name="pin1">First pin: e.g., A-J1/25, A-J7/04</param>
        /// <param name="pin2">Second pin: e.g., A-J8/C;D, A-J4/28GND</param>
        public void CON_MAT(string device, string pin1, string pin2)
        {
            try
            {
                MashaLogger.Log("MatrixFunctions", "CON_MAT", $"device={device}, pin1={pin1}, pin2={pin2}");

                var matrix = HardwareManager.GetMatrix();
                var outputDevice = HardwareManager.ParseOutputDevice(device);

                bool ok = matrix.ConnectMatrix(
                    outputDevice, pin1, pin2,
                    SwitchState.DISABLE, SwitchState.DISABLE, SwitchState.DISABLE);

                if (!ok)
                    MashaLogger.Log("MatrixFunctions", "CON_MAT",
                        $"WARNING: ConnectMatrix failed for pin1={pin1}, pin2={pin2}");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("MatrixFunctions", "CON_MAT", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Disconnect two pins from the matrix.
        /// </summary>
        /// <param name="device">Device name: DMM-1, SCOPE, etc.</param>
        /// <param name="pin1">First pin</param>
        /// <param name="pin2">Second pin</param>
        public void DISCON_MAT(string device, string pin1, string pin2)
        {
            try
            {
                MashaLogger.Log("MatrixFunctions", "DISCON_MAT", $"device={device}, pin1={pin1}, pin2={pin2}");

                var matrix = HardwareManager.GetMatrix();

                bool ok = matrix.DisconnectMatrix(pin1, pin2);

                if (!ok)
                    MashaLogger.Log("MatrixFunctions", "DISCON_MAT",
                        $"WARNING: DisconnectMatrix failed for pin1={pin1}, pin2={pin2}");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("MatrixFunctions", "DISCON_MAT", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Connect a single device/relay path.
        /// Handles: power supply (+5V(PS-02)), relay pins (A-J5/80(SR),
        /// matrix cells (L-01-01), GAL lines (A+:CON/DIS), COMS (COMS_D:TX),
        /// SR prefix (SR:A-J1/40), dot/semicolon pins (A-J3/81.1, A-J3/90;80).
        /// </summary>
        /// <param name="device">Device/relay to connect</param>
        public void CON(string device)
        {
            try
            {
                MashaLogger.Log("MatrixFunctions", "CON", $"device={device}");

                if (string.IsNullOrWhiteSpace(device))
                {
                    MashaLogger.Log("MatrixFunctions", "CON", "Empty device - skipped");
                    return;
                }

                SetRelay(device, "ON", "CON");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("MatrixFunctions", "CON", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Disconnect a single device/relay path.
        /// Handles same device types as CON.
        /// </summary>
        /// <param name="device">Device/relay to disconnect</param>
        public void DISCON(string device)
        {
            try
            {
                MashaLogger.Log("MatrixFunctions", "DISCON", $"device={device}");

                if (string.IsNullOrWhiteSpace(device))
                {
                    MashaLogger.Log("MatrixFunctions", "DISCON", "Empty device - skipped");
                    return;
                }

                
                    SetRelay(device, "OFF", "DISCON");
                
            }
            catch (Exception ex)
            {
                MashaLogger.Log("MatrixFunctions", "DISCON", $"ERROR: {ex.Message}");
                throw;
            }
        }

       


        /// <summary>
        /// Set a relay ON or OFF.
        /// Resolves device name through PinMapping (Config.ini) to Card:Relay.
        /// </summary>
        private void SetRelay(string device, string action, string caller)
        {
            MashaLogger.Log("MatrixFunctions", caller, $"device={device}, action={action}");
            // TODO: Implement when relay card driver is available
        }

    }
}
