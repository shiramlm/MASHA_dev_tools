using System;
using System.Globalization;

namespace MASHA_Wrapper
{
    /// <summary>
    /// Counter/Timer measurement and digital pulse functions.
    /// Hardware: NI PCIe-6738 (counter/timer channels).
    /// </summary>
    public class CounterFunctions
    {
        /// <summary>
        /// Setup counter/timer measurement mode.
        /// Used with CON_MAT(CNTR-CH1/CH2, ...) before, and TC_READ after.
        /// CHK code 136, 4 params, 4 uses (test 105 only).
        /// </summary>
        /// <param name="mode">Measurement mode: "P WIDTH A" (pulse width), "TIME A-B" (interval)</param>
        /// <param name="levelA">Channel A trigger level (e.g., "3", "-3")</param>
        /// <param name="levelB">Channel B trigger level (e.g., "3", "-3")</param>
        /// <param name="programCode">Program code: "PROG-CODE1"</param>
        public void TC_SETUP(string mode, string levelA, string levelB, string programCode)
        {
            try
            {
                double lvlA, lvlB;
                double.TryParse(levelA.Trim(), NumberStyles.Float, CultureInfo.InvariantCulture, out lvlA);
                double.TryParse(levelB.Trim(), NumberStyles.Float, CultureInfo.InvariantCulture, out lvlB);

                MashaLogger.Log("CounterFunctions", "TC_SETUP",
                    $"mode={mode}, levelA={lvlA}, levelB={lvlB}, programCode={programCode}");
                HardwareManager.SetupCounter(mode, lvlA, lvlB);
            }
            catch (Exception ex)
            {
                MashaLogger.Log("CounterFunctions", "TC_SETUP", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Read measurement from counter/timer.
        /// Returns the measured value (time in seconds or frequency).
        /// CHK code 137, 0 params, 1 use (test 105).
        /// </summary>
        /// <param name="result">The measured value</param>
        public void TC_READ(out double result)
        {
            result = 0.0;
            try
            {
                MashaLogger.Log("CounterFunctions", "TC_READ", "Reading counter measurement...");
                result = HardwareManager.ReadCounter();
                MashaLogger.Log("CounterFunctions", "TC_READ", $"result={result}");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("CounterFunctions", "TC_READ", $"ERROR: {ex.Message}");
                throw;
            }
        }

        /// <summary>
        /// Generate a digital pulse via DAQmx Counter Output (CO).
        /// CHK code 128, 4 params, 61 uses (tests 6, 34, 110).
        ///
        /// P1 = target line (SET A, SET Q, LD-01-06)
        /// P2 = bit count (always 1 when present)
        /// P3 = value/level (always 1 when present)
        /// P4 = pulse duration/count (1, 2, 170, 171, 461, 1000)
        /// </summary>
        /// <param name="target">Target line: "SET A", "SET Q", "LD-01-06"</param>
        /// <param name="bitCount">Number of bits (always "1" when present)</param>
        /// <param name="level">Signal level ("1" when present)</param>
        /// <param name="duration">Pulse duration/count (e.g., "1", "1000", "170")</param>
        public void SET_DG_PLS(string target, string bitCount = "", string level = "", string duration = "")
        {
            try
            {
                MashaLogger.Log("CounterFunctions", "SET_DG_PLS",
                    $"target={target}, bitCount={bitCount}, level={level}, duration={duration}");

                // Parse pulse count
                int pulseCount = 1;
                if (!string.IsNullOrWhiteSpace(duration))
                    int.TryParse(duration.Trim(), out pulseCount);
                if (pulseCount < 1) pulseCount = 1;

                // Generate pulse(s) via DAQmx Counter Output
                HardwareManager.GeneratePulse(target, pulseCount);

                MashaLogger.Log("CounterFunctions", "SET_DG_PLS",
                    $"Pulse on '{target}': {pulseCount} pulses via Counter Output");
            }
            catch (Exception ex)
            {
                MashaLogger.Log("CounterFunctions", "SET_DG_PLS", $"ERROR: {ex.Message}");
                throw;
            }
        }
    }
}
