using System;
using System.Collections.Generic;
using System.IO;

namespace MASHA_Wrapper
{
    /// <summary>
    /// Represents the physical mapping of a logical pin
    /// </summary>
    public class PinInfo
    {
        public int Card { get; set; }
        public int Relay { get; set; }
    }

    /// <summary>
    /// Reads and manages pin mappings from INI configuration file
    /// </summary>
    public class PinMapping
    {
        private readonly Dictionary<string, PinInfo> _pinMap = new Dictionary<string, PinInfo>();
        private readonly string _configPath;

        public PinMapping(string configPath)
        {
            _configPath = configPath;
            LoadConfig();
        }

        private void LoadConfig()
        {
            if (!File.Exists(_configPath))
                throw new FileNotFoundException($"Config file not found: {_configPath}");

            var lines = File.ReadAllLines(_configPath);
            bool inMatrixSection = false;

            foreach (var line in lines)
            {
                var trimmedLine = line.Trim();

                if (string.IsNullOrEmpty(trimmedLine) || trimmedLine.StartsWith(";"))
                    continue;

                if (trimmedLine == "[MATRIX_PINS]")
                {
                    inMatrixSection = true;
                    continue;
                }

                if (trimmedLine.StartsWith("["))
                {
                    inMatrixSection = false;
                    continue;
                }

                if (inMatrixSection && trimmedLine.Contains("="))
                {
                    ParsePinLine(trimmedLine);
                }
            }
        }

        private void ParsePinLine(string line)
        {
            // Format: A-J1/25 = Card:1, Relay:25
            var parts = line.Split('=');
            if (parts.Length != 2)
                return;

            var pinName = parts[0].Trim();
            var values = parts[1].Trim();

            var pinInfo = new PinInfo();

            foreach (var pair in values.Split(','))
            {
                var keyValue = pair.Trim().Split(':');
                if (keyValue.Length != 2)
                    continue;

                var key = keyValue[0].Trim();
                var value = int.Parse(keyValue[1].Trim());

                switch (key.ToUpper())
                {
                    case "CARD":
                        pinInfo.Card = value;
                        break;
                    case "RELAY":
                        pinInfo.Relay = value;
                        break;
                }
            }

            _pinMap[pinName] = pinInfo;
        }

        /// <summary>
        /// Gets the physical pin info for a logical pin name
        /// </summary>
        public PinInfo GetPinInfo(string pinName)
        {
            PinInfo info;
            return _pinMap.TryGetValue(pinName, out info) ? info : null;
        }

        /// <summary>
        /// Checks if a pin exists in the configuration
        /// </summary>
        public bool PinExists(string pinName)
        {
            return _pinMap.ContainsKey(pinName);
        }
    }
}
