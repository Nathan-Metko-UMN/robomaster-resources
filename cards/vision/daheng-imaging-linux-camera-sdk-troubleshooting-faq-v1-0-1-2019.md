# Daheng Imaging Linux Camera SDK: Troubleshooting FAQ (V1.0.1, 2019)

<!-- source: https://github.com/cpeterz/notes -->
<!-- section: vision/camera-calibration -->
<!-- about: Short Daheng Imaging FAQ for GigE cameras on Linux: cameras not found, 0.0 frame rate, incomplete frames and CPU power-saving packet loss. -->

Three-page vendor FAQ from Daheng Imaging (Beijing), V1.0.1 dated 2019-05-20, on fixing GigE industrial cameras under Linux. It is not RoboMaster-specific and covers only GigE, not USB, cameras. Some commands are dated for current Ubuntu releases.

[Chinese PDF](https://raw.githubusercontent.com/cpeterz/notes/master/Linux%E7%89%88SDK%E5%B8%B8%E8%A7%81%E9%97%AE%E9%A2%98%E8%A7%A3%E7%AD%94.pdf) · [Repo](https://github.com/cpeterz/notes) · 3 pages

## Key points

- Camera or interface missing in GalaxyView or GxGigeIPConfig: check the cable and that the camera LED is green, give the PC a manual IP instead of automatic, and turn off the firewall, which can block both discovery and image data.
- Camera on another subnet, or on one of several network cards, not found: Linux reverse path filtering is a likely cause. List its state with: sysctl -a 2>/dev/null | grep '\.rp_filter' (1 means on).
- To turn the filter off, set net.ipv4.conf.all.rp_filter=0 first, then the same key for each camera network card, using sudo sysctl. It returns after a reboot unless the settings are also put in /etc/sysctl.conf.
- Still not found with the filter off: check whether the camera and the network card have the same IP address. Change the card's IP or move the camera to another card, then search again.
- Capture and display rate stuck at 0.0: check the cable and power, then the stream statistics in the property list. If many frames are incomplete, raise the data block timeout.
- Incomplete frames: if the network card supports jumbo frames, set its MTU to 8192 and the camera's stream packet size to 8192. If that is not enough, increase the packet interval; for high-resolution cameras, also raise the block timeout.
- Many incomplete frames on a Jetson TK1 are blamed on CPU power saving causing packet loss. The fix is the performance governor, set through cpufrequtils, plus disabling the ondemand service so the setting survives a reboot.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Camera or interface not found: connection, manual IP, firewall |
| 1-2 | Reverse path filtering: check, disable, make permanent |
| 2 | Camera still not found; frame rate of 0.0 |
| 3 | Incomplete frames: MTU, packet size, packet interval, timeout |
| 3 | Jetson TK1 packet loss and CPU governor; vendor support contacts |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
