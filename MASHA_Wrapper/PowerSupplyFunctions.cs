using System;
using System.Globalization;

namespace MASHA_Wrapper
{
    /// <summary>
    /// Power supply control functions.
    /// Wraps ITECH2700 power supply driver operations.
    /// </summary>
    public class PowerSupplyFunctions
    {
        // HP power supply uses channel 1 on the ITECH2700
        private const string HpChannel = "1";

        /// <summary>
        /// Parse a value string like "24V", "4A", "0.1" into a double.
        /// Strips trailing unit letters (V, A, HZ, etc.).
        /// </summary>
        private static double ParseValue(string value)
        {
            if (string.IsNullOrWhiteSpace(value))
                return 0.0;

            string trimmed = value.Trim().ToUpperInvariant();
            // Strip known unit suffixes
            foreach (var suffix in new[] { "V", "A", "HZ", "MV", "MA" })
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
        /// Disconnect high-power power supply.
        /// SEQ: 1,13,28,33,61,62,128,129,131-142
        /// </summary>
        public void DCON_PS_HP()
        {
            try
            {
                MashaLogger.Log("PowerSupplyFunctions", "DCON_PS_HP");
                var ps = HardwareManager.GetPs();
                ps.SetupOutput(false, HpChannel);
                MashaLogger.Log("PowerSupplyFunctions", "DCON_PS_HP", $"Channel {HpChannel} output OFF");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "DCON_PS_HP", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Connect power supply output at specified voltage.
        /// </summary>
        /// <param name="supply_name">Power supply identifier: e.g., PS-01</param>
        /// <param name="voltage">Output voltage</param>
        public void CON_PS(string supply_name, double voltage)
        {
            try
            {
                MashaLogger.Log("PowerSupplyFunctions", "CON_PS", $"supply={supply_name}, voltage={voltage}");
                string channel = HardwareManager.GetPsChannel(supply_name);
                var ps = HardwareManager.GetPs();
                ps.SetVoltage(voltage, channel);
                ps.SetCurrent(HardwareManager.GetPsCurrentLimit(), channel);
                ps.SetupOutput(true, channel);
                MashaLogger.Log("PowerSupplyFunctions", "CON_PS", $"Channel {channel} ON at {voltage}V, {HardwareManager.GetPsCurrentLimit()}A limit");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "CON_PS", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Connect power supply output using default voltage from Config.ini.
        /// </summary>
        /// <param name="supply_name">Power supply identifier: e.g., PS-01</param>
        public void CON_PS(string supply_name)
        {
            try
            {
                double voltage = HardwareManager.GetPsVoltage(supply_name);
                MashaLogger.Log("PowerSupplyFunctions", "CON_PS", $"supply={supply_name}, defaultVoltage={voltage}");
                CON_PS(supply_name, voltage);
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "CON_PS(default)", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Disconnect power supply output (turn off channel, keep VISA session alive).
        /// </summary>
        /// <param name="supply">Power supply identifier</param>
        public void DCON_PS(string supply)
        {
            try
            {
                MashaLogger.Log("PowerSupplyFunctions", "DCON_PS", $"supply={supply}");
                string channel = HardwareManager.GetPsChannel(supply);
                HardwareManager.GetPs().SetupOutput(false, channel);
                MashaLogger.Log("PowerSupplyFunctions", "DCON_PS", $"Channel {channel} output OFF");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "DCON_PS", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Connect high-power (HP) power supply to its terminals.
        /// CHK code 134, 4 params, 28 uses.
        /// SEQ: 1,12,13,16,19,28,33,36,57,61,62,63,128,129,131-142
        /// Hebrew: מוציא מתח מספק המתח הגבוה (HP) להדקיו
        /// </summary>
        /// <param name="voltage">Output voltage: e.g., 24V</param>
        /// <param name="connection">Connection type: e.g., V-4Hi/4Lo</param>
        /// <param name="reference">Reference: e.g., V/GND</param>
        /// <param name="currentLimit">Current limit: e.g., 4A</param>
        public void CON_PS_HP(string voltage, string connection, string reference, string currentLimit)
        {
            try
            {
                MashaLogger.Log("PowerSupplyFunctions", "CON_PS_HP", $"voltage={voltage}, connection={connection}, reference={reference}, currentLimit={currentLimit}");
                double volts = ParseValue(voltage);
                double amps = ParseValue(currentLimit);
                var ps = HardwareManager.GetPs();
                ps.SetVoltage(volts, HpChannel);
                ps.SetCurrent(amps, HpChannel);
                ps.SetupOutput(true, HpChannel);
                MashaLogger.Log("PowerSupplyFunctions", "CON_PS_HP", $"HP channel {HpChannel} ON at {volts}V, {amps}A limit");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "CON_PS_HP", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Connect 10V supplies to connector.
        /// CHK code 317, 0 uses — not used in any SEQ.
        /// Hebrew: חיבור ספקי 10V למחבר
        /// </summary>
        /// <param name="connector">Connector identifier</param>
        public void CON_10V(string connector)
        {
            try
            {
                MashaLogger.Log("PowerSupplyFunctions", "CON_10V", $"connector={connector}");
                // TODO: Connect 10V supplies to specified connector
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "CON_10V", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Disconnect 10V supplies from connector.
        /// CHK code 318, 0 uses — not used in any SEQ.
        /// Hebrew: ניתוק ספקי 10V מהמחבר
        /// </summary>
        /// <param name="connector">Connector identifier</param>
        public void DISCON_10V(string connector)
        {
            try
            {
                MashaLogger.Log("PowerSupplyFunctions", "DISCON_10V", $"connector={connector}");
                // TODO: Disconnect 10V supplies from specified connector
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "DISCON_10V", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Set output voltage of HP power supply (SP-10).
        /// CHK code 325, 0 uses — not used in any SEQ.
        /// Hebrew: קביעת מתח מוצא של ספק SP-10 (ספק HP)
        /// </summary>
        /// <param name="voltage">Target voltage value</param>
        public void PS_V_SET(string voltage)
        {
            try
            {
                MashaLogger.Log("PowerSupplyFunctions", "PS_V_SET", $"voltage={voltage}");
                double volts = ParseValue(voltage);
                HardwareManager.GetPs().SetVoltage(volts, HpChannel);
                MashaLogger.Log("PowerSupplyFunctions", "PS_V_SET", $"HP channel voltage set to {volts}V");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "PS_V_SET", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Set current limit of HP power supply (SP-10).
        /// CHK code 326, 0 uses — not used in any SEQ.
        /// Hebrew: קביעת מגבלת זרם של ספק SP-10 (ספק HP)
        /// </summary>
        /// <param name="current">Current limit value</param>
        public void PS_I_SET(string current)
        {
            try
            {
                MashaLogger.Log("PowerSupplyFunctions", "PS_I_SET", $"current={current}");
                double amps = ParseValue(current);
                HardwareManager.GetPs().SetCurrent(amps, HpChannel);
                MashaLogger.Log("PowerSupplyFunctions", "PS_I_SET", $"Channel {HpChannel} current limit set to {amps}A");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "PS_I_SET", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Read output data from the power supply.
        /// CHK code 327, 0 uses — not used in any SEQ.
        /// Hebrew: קריאת נתוני המוצא של הספק
        /// </summary>
        /// <param name="param">What to read (voltage/current)</param>
        /// <param name="result">The read value</param>
        public void PS_READ(string param, out double result)
        {
            result = 0.0;
            try
            {
                MashaLogger.Log("PowerSupplyFunctions", "PS_READ", $"param={param}");
                var ps = HardwareManager.GetPs();
                string p = param.Trim().ToUpperInvariant();
                if (p.Contains("CURR") || p.Contains("I"))
                {
                    ps.MeasureCurrent(HpChannel, out result);
                }
                else
                {
                    ps.MeasureVoltage(HpChannel, out result);
                }

                MashaLogger.Log("PowerSupplyFunctions", "PS_READ", $"param={param}, result={result}");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "PS_READ", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Connect voltage at interface connector to UUT.
        /// CHK code 302, 2 params, 5 uses.
        /// SEQ: 102
        /// Hebrew: מחבר מתח במחבר ממשק ליח"ן
        /// </summary>
        /// <param name="param1">Connection parameter 1</param>
        /// <param name="param2">Connection parameter 2</param>
        public void CON_DO_10(string param1, string param2)
        {
            try
            {
                MashaLogger.Log("PowerSupplyFunctions", "CON_DO_10", $"param1={param1}, param2={param2}");
                // TODO: Connect voltage at interface connector to UUT
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "CON_DO_10", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Connect internal/external reference voltage to resolver simulator.
        /// CHK code 307, 3 params, 17 uses.
        /// SEQ: 6,48,49,57,73,98,102,104,105
        /// Hebrew: מחבר מתח ייחוס פנימי או חיצוני לרז.סימ
        /// </summary>
        /// <param name="resolver">Resolver channel: RO-01, RO-02, RO-CHAN</param>
        /// <param name="reference">Reference source: REF EXTERN</param>
        /// <param name="enable">Enable/selector: 0, 1</param>
        public void CON_VREF(string resolver, string reference, string enable)
        {
            try
            {
                MashaLogger.Log("PowerSupplyFunctions", "CON_VREF", $"resolver={resolver}, reference={reference}, enable={enable}");
                // TODO: Connect reference voltage to resolver simulator
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "CON_VREF", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Set resolver simulator output.
        /// CHK code 328, 3 params, 75 uses.
        /// SEQ: 47,51,54,58,60,87,88,90,94,95
        /// </summary>
        /// <param name="resolver">Resolver channel: RO-01, RO-02, RO-CHAN</param>
        /// <param name="voltage">Output voltage/amplitude: e.g., 11.8V</param>
        /// <param name="angle">Angle in degrees: e.g., 0, 6, 12, 18, 30</param>
        public void RO_SET(string resolver, string voltage, string angle)
        {
            try
            {
                MashaLogger.Log("PowerSupplyFunctions", "RO_SET", $"resolver={resolver}, voltage={voltage}, angle={angle}");
                // TODO: Set resolver simulator output voltage and angle
            }
            catch (Exception ex)
            {
                MashaLogger.Log("PowerSupplyFunctions", "RO_SET", $"ERROR: {ex.Message}");
                throw;
            }
        }
    }
}
