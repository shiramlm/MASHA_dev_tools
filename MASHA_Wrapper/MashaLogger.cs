using System;
using System.IO;

namespace MASHA_Wrapper
{
    /// <summary>
    /// Lightweight logger for MASHA wrapper functions.
    /// Writes to C:\MASHA_Logs\MASHA_{date}.log with daily rotation.
    /// Thread-safe and exception-safe (logging never crashes the test).
    /// </summary>
    public static class MashaLogger
    {
        private static readonly string LogDir = @"C:\MASHA_Logs";
        private static readonly object _lock = new object();

        /// <summary>
        /// Log a function call with its parameters.
        /// </summary>
        /// <param name="className">The wrapper class name (e.g. "MatrixFunctions")</param>
        /// <param name="methodName">The method name (e.g. "CON_MAT")</param>
        /// <param name="parameters">Formatted parameter string (e.g. "device=DMM-1, pin1=A-J1/25")</param>
        public static void Log(string className, string methodName, string parameters = "")
        {
            try
            {
                lock (_lock)
                {
                    if (!Directory.Exists(LogDir))
                        Directory.CreateDirectory(LogDir);

                    string fileName = $"MASHA_{DateTime.Now:yyyy-MM-dd}.log";
                    string filePath = Path.Combine(LogDir, fileName);
                    string timestamp = DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss.fff");

                    string line = string.IsNullOrEmpty(parameters)
                        ? $"{timestamp} | {className}.{methodName} | CALLED |"
                        : $"{timestamp} | {className}.{methodName} | CALLED | {parameters}";

                    File.AppendAllText(filePath, line + Environment.NewLine);
                }
            }
            catch
            {
                // Logging must never crash the test
            }
        }
    }
}
