# Hikrobot USB3.0 area-scan camera user manual (MV-CA016-10UC file, v2.2.1, Dec 2022)

<!-- source: https://github.com/hdmkindom/tracker_plus -->
<!-- section: parts/cameras -->
<!-- about: Hikrobot manual for USB3.0 industrial cameras such as the MV-CA016-10UC: pinout, trigger wiring, exposure, white balance, saved settings and troubleshooting. -->

Hikrobot's general manual for its USB3.0 industrial area-scan cameras, version 2.2.1 of 19 Dec 2022. The file is named after the MV-CA016-10UC and comes from the tracker_plus repository. It covers the whole family, so resolution, frame rate and size for one model are in that model's datasheet, not here.

[Chinese PDF](https://raw.githubusercontent.com/hdmkindom/tracker_plus/master/help/MV-CA016-10UC%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Repo](https://github.com/hdmkindom/tracker_plus) · 109 pages · Hikrobot (manufacturer)

## Key points

- Connections: C-mount lens (17.45 mm back focal distance, +/-0.15 mm), Micro USB3.0 type B cable fixed with M2 screws, and a 6-pin P7 power and I/O connector. The camera can run from USB alone or from a separate supply.
- 6-pin connector: 1 camera power, 2 Line 0+ isolated input, 3 Line 2 configurable input or output, 4 Line 1+ isolated output, 5 ground for the isolated signals, 6 power ground (also the Line 2 return).
- Hardware trigger levels: Line 0 reads low at 0-1 V and high at 3.3-24 V; Line 2 reads low at 0-0.3 V and high at 3.3-24 V. Voltages in between are unstable and breakdown is 30 V. Connect ground before driving Line 2 or the pin may be damaged.
- Line 2 responds faster as a trigger input: its delay is under 1 us, while Line 0 takes 1.8-4.6 us on the rising edge and 16.8-22 us on the falling edge. Line 2 is not listed as optically isolated. Output current is limited to 25 mA on Line 1 and Line 2.
- Frame rate is limited by sensor readout time, exposure time, USB bandwidth and pixel format. A shorter ROI height speeds up readout, and 8-bit Bayer needs a third of the data of RGB 8. Read the real rate in Resulting Frame Rate.
- To brighten the image, the manual's order is exposure time first, then analog gain, then digital gain, because digital gain adds the most visible noise. Turning on external trigger switches continuous auto exposure to manual.
- White balance starts in continuous auto. The manual advises calibrating on a white sheet that fills the view, at image brightness 120-160, then locking it to manual and saving it. Repeat when the lighting changes.
- Settings return to defaults after a restart unless saved. Store them in one of three user sets with User Set Save, then select that set in User Set Default so it loads at power-up.
- Strobe output can signal events such as exposure start to lights or other external devices, with adjustable duration, delay and pre-delay. With exposure start as the source, a duration of 0 makes the pulse as long as the exposure.
- LED: fast blue blink means streaming at USB3.0, slow blue blink means streaming at only USB2.0, very slow blue means external trigger mode, very slow red means no data connection, steady red means a fault or failed firmware update.
- If the camera drops out while running, the manual suggests plugging directly into the PC port, securing the connector (for example with glue), a better cable of suitable length, grounding, ferrite rings, and a separate 12 V supply.
- Keep camera cables more than 10 cm from motor and high-power wiring, and separate power from data lines. The MVS desktop client runs on Windows, Linux and macOS; the client and SDK are on Hikrobot's website.

## Where to look

| Pages | Topic |
|---|---|
| 11-13 | Features, connectors, 6-pin pinout and required accessories |
| 14-20 | Mounting, MVS client install, USB driver check, main window |
| 21-25 | Global and rolling shutter, overlapped exposure |
| 26-27 | Frame rate limits and acquisition modes |
| 28-37 | Trigger sources, delay, caching, edge choice, debounce |
| 38-42 | Strobe output: event sources, duration, delay, pre-delay |
| 43-47 | Electrical limits and delays for Lines 0, 1 and 2 |
| 47-51 | Wiring diagrams for PNP, NPN and switch devices |
| 52-61 | ROI, mirroring, pixel formats, test images, binning, decimation |
| 61-68 | Exposure, parameter cycling, HDR, gain, brightness |
| 68-79 | White balance, gamma, sharpness, noise, color, LUT, shading |
| 80-89 | Device info, embedded image data, events, transfer control |
| 90-92 | Saving user sets and updating firmware |
| 93-95 | LED states and troubleshooting table |
| 96-103 | Index of camera parameters by section |
| 104-107 | Revision history |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
