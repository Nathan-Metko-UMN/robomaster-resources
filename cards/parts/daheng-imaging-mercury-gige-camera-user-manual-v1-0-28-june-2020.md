# Daheng Imaging MERCURY GigE Camera User Manual, V1.0.28 (June 2020)

<!-- source: https://github.com/cpeterz/notes -->
<!-- section: parts/cameras -->
<!-- about: Daheng MERCURY GigE camera manual with model specs, wiring pinout, trigger setup, frame rate formulas and troubleshooting. -->

Manufacturer manual by Daheng Imaging for its MERCURY MER-G and MER-G-P (PoE) Gigabit Ethernet industrial cameras, V1.0.28 dated 2020-06-05. It is not a RoboMaster team document. Newer models and software may differ from what it describes.

[Chinese PDF](https://raw.githubusercontent.com/cpeterz/notes/master/%E6%B0%B4%E6%98%9F%E7%B3%BB%E5%88%97GigE%E6%95%B0%E5%AD%97%E7%9B%B8%E6%9C%BA%E5%BA%94%E7%94%A8%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Repo](https://github.com/cpeterz/notes) · 176 pages

## Key points

- Two families: MER-G takes only 12 VDC (±10%) through the 8-pin I/O connector, is 29 x 29 x 29 mm and weighs 60 g. MER-G-P also accepts PoE (IEEE 802.3af), is 38.3 x 29 x 29 mm and weighs 75 g. Power draw is under 3 W at 12 V, or under 3.75 W on PoE.
- Fast global-shutter options: MER-031-300 (640x480, 300 fps), MER-041-302 (720x540, Sony IMX287), MER-050-200 (800x600, 200 fps), MER-051-120 (808x608, 120 fps), MER-131-75 (1280x1024, 75 fps) and MER-231-41 (1920x1200, 41 fps). GC means color, GM means mono.
- MER-041-302 runs at only about 99 fps with default settings. To reach 302 fps, raise the packet size to 8192 and lower the reserved bandwidth to 5; the network card and any switch must support jumbo frames.
- Shutter type matters for moving targets: global shutter exposes all rows together, so motion does not skew the image. The MER-130, 500, 630, 1070, 1220, 1520 and 2000 models are rolling shutter, which the manual suggests for static scenes.
- I/O pins: 1 and 3 are the isolated input Line0 (+/-), 2 is ground, 4 is +12 V in, 5 and 6 are GPIO Line2 and Line3, 7 and 8 are the isolated output Line1 (-/+). Reversed supply polarity can burn the camera. Connect ground before driving Line2 or Line3.
- For hardware trigger on Line0, add a series resistor: 680 ohm at 9 V, 1 kohm at 12 V, 2 kohm at 24 V. Line2/3 read low below 0.6 V and high from 1.9 V to 24 V. The trigger filter can be set from 0 to 5000 us.
- Frame rate is limited by the slowest of sensor readout, exposure time and network bandwidth. Example: 1500-byte packets with a packet delay of 1000 give 468 Mbps, or 29 fps at 1628x1236 in 8-bit. A smaller ROI height shortens readout on most models.
- Lens and mounting: standard C-mount, 17.526 mm flange distance, lens thread shorter than 11.3 mm. Focal length = sensor size x working distance / field of view. Use M3 screws with 2.7 mm engagement; the wrong length can strip or punch through the thread.
- Rear LED: off means no power, solid yellow means no network link, solid green means linked but idle, flashing green means data is flowing. Flashing yellow means a saved-parameter error; flashing red and green means initialization failed.
- Setup uses the Galaxy SDK (Windows, Linux, Android), the GalaxyView demo program and GxGigeIPConfig.exe, which can assign matching static IPs in one click. If capture starts but no image appears, check packet size and jumbo frames, then load the default parameter set.
- For noise immunity, use shielded CAT-5e or better, ground the shield close by at a single point, and keep the camera away from motors and relays. Operating range is 0 to 45 C.

## Where to look

| Pages | Topic |
|---|---|
| 14-15 | Shielding, grounding, environment, certifications |
| 16-19 | Software package, power, drivers, first capture |
| 20-109 | Specs and spectral response for each model |
| 33-36 | MER-041-302 (IMX287) specs |
| 49-54 | MER-131-75 specs |
| 74-78 | MER-231-41 (IMX249) specs |
| 110-112 | Dimensions, C-mount, mounting screws |
| 113-115 | Filters and lens selection |
| 116-123 | LED states, connector pinout, I/O circuits |
| 124-133 | I/O setup, acquisition modes, trigger delay |
| 134-138 | Shutter types, exposure ranges, overlap |
| 138-153 | Gain, pixel formats, ROI, auto functions, parameter sets |
| 154-161 | Frame rate and bandwidth formulas |
| 162-163 | Camera events |
| 164-171 | IP configuration and frame rate tools |
| 172-173 | Troubleshooting table |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
