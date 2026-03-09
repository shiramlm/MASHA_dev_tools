using System;
using System.Globalization;

namespace MASHA_Wrapper
{
    /// <summary>
    /// Analog output functions via NI PCIe-6738 DAQmx card.
    /// Handles DC voltage output, AC waveform generation, and disconnection.
    /// </summary>
    public class AnalogOutputFunctions
    {
        /// <summary>
        /// Parse a value string like "24V", "4A", "0.1", "-3V", "0.1HZ" into a double.
        /// Strips trailing unit letters (V, A, HZ, etc.).
        /// </summary>
        private static double ParseValue(string value)
        {
            if (string.IsNullOrWhiteSpace(value))
                return 0.0;

            string trimmed = value.Trim().ToUpperInvariant();
            foreach (var suffix in new[] { "HZ", "MV", "MA", "V", "A" })
            {
                if (trimmed.EndsWith(suffix))
                {
                    trimmed = trimmed.Substring(0, trimmed.Length - suffix.Length).Trim();
                    break;
                }
            }

            double result;
            if (double.TryParse(trimmed, NumberStyles.Float, CultureInfo.InvariantCulture, out result))
                return result;

            throw new ArgumentException($"Cannot parse numeric value from '{value}'");
        }

        /// <summary>
        /// Connect DC analog output - set voltage on a DAQmx AO channel.
        /// CHK code 312, 2 params, 171 uses across 33 test files.
        /// Channel can be a named channel (SPI1/SERVO) or pin (A-J9/25).
        /// </summary>
        /// <param name="channel">Output channel: e.g., SPI1/SERVO, A-J9/25, for MUXT_2</param>
        /// <param name="voltage">Voltage value: e.g., 0V, 0.1, -3V</param>
        public void CON_AO_DC(string channel, string voltage)
        {
            try
            {
                double volts = ParseValue(voltage);
                MashaLogger.Log("AnalogOutputFunctions", "CON_AO_DC",
                    $"channel={channel}, voltage={voltage} -> {volts}V");
                HardwareManager.WriteAoVoltage(channel, volts);
            }
            catch (Exception ex)
            {
                MashaLogger.Log("AnalogOutputFunctions", "CON_AO_DC", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Disconnect DC analog output - write 0V and stop the AO channel.
        /// CHK code 313, 1 param, 13 uses.
        /// </summary>
        /// <param name="channel">Channel/pin to disconnect: e.g., A-J5/48, A-J9/25</param>
        public void DCON_AO_DC(string channel)
        {
            try
            {
                MashaLogger.Log("AnalogOutputFunctions", "DCON_AO_DC", $"channel={channel}");
                HardwareManager.StopAoChannel(channel);
            }
            catch (Exception ex)
            {
                MashaLogger.Log("AnalogOutputFunctions", "DCON_AO_DC", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Connect AC analog output - generate continuous sine waveform on AO channel.
        /// CHK code 315, 2 params, 2 uses.
        /// </summary>
        /// <param name="amplitude">Output amplitude: e.g., 1V</param>
        /// <param name="frequency">Output frequency: e.g., 0.1HZ</param>
        public void CON_AO_AC(string amplitude, string frequency)
        {
            try
            {
                double amp = ParseValue(amplitude);
                double freq = ParseValue(frequency);
                MashaLogger.Log("AnalogOutputFunctions", "CON_AO_AC",
                    $"amplitude={amplitude} -> {amp}V, frequency={frequency} -> {freq}Hz");
                // AC output uses the default AO channel (same as last CON_AO_DC or SPI1/SERVO)
                HardwareManager.WriteAoWaveform("AC_OUT", amp, freq);
            }
            catch (Exception ex)
            {
                MashaLogger.Log("AnalogOutputFunctions", "CON_AO_AC", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Disconnect AC analog output - stop the AC waveform generation.
        /// CHK code 316, 1 param, 2 uses.
        /// </summary>
        /// <param name="channel">AC output channel to disconnect</param>
        public void DCON_AO_AC(string channel)
        {
            try
            {
                MashaLogger.Log("AnalogOutputFunctions", "DCON_AO_AC", $"channel={channel}");
                HardwareManager.StopAoChannel("AC_OUT");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("AnalogOutputFunctions", "DCON_AO_AC", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Set analog output voltage on a pin via DAQmx AO channel.
        /// CHK code 141, 2 params, 159 uses.
        /// </summary>
        /// <param name="pin">Target pin: e.g., A-J3/28, A-J9/25</param>
        /// <param name="voltage">Voltage value: e.g., -3V, 0V, 3V, 9V</param>
        public void AO_SET(string pin, string voltage)
        {
            try
            {
                double volts = ParseValue(voltage);
                MashaLogger.Log("AnalogOutputFunctions", "AO_SET",
                    $"pin={pin}, voltage={voltage} -> {volts}V");
                HardwareManager.WriteAoVoltage(pin, volts);
            }
            catch (Exception ex)
            {
                MashaLogger.Log("AnalogOutputFunctions", "AO_SET", $"ERROR: {ex.Message}");
                throw;
            }
        }
    }
}
