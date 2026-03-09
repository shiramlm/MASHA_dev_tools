using System;
using System.Globalization;

namespace MASHA_Wrapper
{
    /// <summary>
    /// Servo motor control functions.
    /// Controls servo gain, multiplexer, and calibration.
    /// </summary>
    public class ServoFunctions
    {
        /// <summary>
        /// Set servo gain value.
        /// </summary>
        /// <param name="channel">Servo channel: e.g., D2A2</param>
        /// <param name="gain">Gain value: e.g., 0</param>
        public void SERVO_GAIN(string channel, string gain)
        {
            try
            {
                double gainValue;
                if (!double.TryParse(gain.Trim(), NumberStyles.Float, CultureInfo.InvariantCulture, out gainValue))
                    throw new ArgumentException($"Cannot parse gain value from '{gain}'");

                MashaLogger.Log("ServoFunctions", "SERVO_GAIN",
                    $"channel={channel}, gain={gain} -> {gainValue}V");
                HardwareManager.WriteAoVoltage(channel, gainValue);
            }
            catch (Exception ex)
            {
                MashaLogger.Log("ServoFunctions", "SERVO_GAIN", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Connect servo multiplexer relay channels via YAV card.
        /// Each non-empty parameter is a MUX relay name (e.g., "MUXC-7 INP") to turn ON.
        /// CHK.TBL declares 4 params; calls use 1-4 depending on routing complexity.
        /// </summary>
        /// <param name="mux1">First MUX relay (always present)</param>
        /// <param name="mux2">Second MUX relay (optional)</param>
        /// <param name="mux3">Third MUX relay (optional)</param>
        /// <param name="mux4">Fourth MUX relay (optional)</param>
        public void SERVO_MUX(string mux1, string mux2 = "", string mux3 = "", string mux4 = "")
        {
            MashaLogger.Log("ServoFunctions", "SERVO_MUX", $"mux1={mux1}, mux2={mux2}, mux3={mux3}, mux4={mux4}");

            ConnectMux(mux1);
            ConnectMux(mux2);
            ConnectMux(mux3);
            ConnectMux(mux4);
        }

        /// <summary>
        /// Connect a single MUX relay if the name is non-empty.
        /// </summary>
        private void ConnectMux(string muxName)
        {
            if (string.IsNullOrWhiteSpace(muxName))
                return;

            MashaLogger.Log("ServoFunctions", "SERVO_MUX", $"ConnectMux: {muxName}");
            // TODO: Implement when relay card driver is available
        }

        /// <summary>
        /// Perform servo calibration.
        /// </summary>
        /// <param name="channel">Calibration channel</param>
        /// <param name="param1">Calibration parameter 1</param>
        /// <param name="param2">Calibration parameter 2</param>
        public void SERVO_CAL(string channel, string param1, string param2)
        {
            try
            {
                double startValue;
                double endValue;
                if (!double.TryParse(param1.Trim(), NumberStyles.Float, CultureInfo.InvariantCulture, out startValue))
                    throw new ArgumentException($"Cannot parse calibration start value from '{param1}'");
                if (!double.TryParse(param2.Trim(), NumberStyles.Float, CultureInfo.InvariantCulture, out endValue))
                    throw new ArgumentException($"Cannot parse calibration end value from '{param2}'");

                MashaLogger.Log("ServoFunctions", "SERVO_CAL",
                    $"channel={channel}, start={startValue}, end={endValue}");

                // Calibration: write start value, then end value to the D2A channel
                HardwareManager.WriteAoVoltage(channel, startValue);
                System.Threading.Thread.Sleep(100);
                HardwareManager.WriteAoVoltage(channel, endValue);

                MashaLogger.Log("ServoFunctions", "SERVO_CAL",
                    $"Calibration complete: {channel} set to {endValue}V");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("ServoFunctions", "SERVO_CAL", $"ERROR: {ex.Message}");
                throw;
            }
        }
    }
}
