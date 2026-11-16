# Analysis of Dark Pixels Challenge

## Overview
- Category: Hardware / Signal Analysis
- Artifact: `capture.sal` (Saleae Logic 2 capture file)
- Description: "A recovered device spent its final moments staring into the void. Its display is dead, but its last secret may not be."
- Hypothesis: The capture contains bus communication (likely I2C or SPI) driving a display (such as SSD1306 OLED, LCD, or e-paper). Reconstructing the display frames should reveal the flag.

## Signal Properties (from meta.json)
- Sample Rate: 24,000,000 Hz (24 MHz)
- Active Channels: Channel 0 (189 KB compressed/bin), Channel 1 (1049 KB compressed/bin). Channels 2-7 are minimal size (idle).
- Metadata hints: I2C analyzer table structure present in Saleae UI settings.
