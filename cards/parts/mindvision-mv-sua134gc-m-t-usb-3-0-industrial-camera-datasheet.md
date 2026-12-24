# MindVision MV-SUA134GC/M-T USB 3.0 industrial camera datasheet

<!-- source: https://github.com/Meta-Team/Datasheets -->
<!-- section: parts/cameras -->
<!-- about: Datasheet for a 1280 x 1024, 211 FPS global shutter USB 3.0 camera, with specs, I/O wire colors and a mechanical drawing. -->

Two-page manufacturer datasheet from MindVision for a small 1.3 MP global shutter USB 3.0 camera, sold in color (GC) and mono (GM) versions. The copy sits in Meta-Team's datasheet repository and is dated 2024-08-14. It is not tied to a robot or season.

[Chinese PDF](https://raw.githubusercontent.com/Meta-Team/Datasheets/master/MindVision%20MV-SUA134GC-T.pdf) · [Repo](https://github.com/Meta-Team/Datasheets) · 2 pages

## Key points

- Sensor: 1/2 inch global shutter CMOS, 1280 x 1024 at up to 211 FPS, 4.8 um pixels, 8-bit pixel depth. Custom regions of interest are supported.
- Exposure can be set from 0.0045 ms to 584 ms. Listed sensitivity is 7.3 V/lux-s at 540 nm and maximum gain is 16.5x.
- Size and power: 29 x 29 x 32.7 mm without the lens mount and rear connectors, under 75 g, powered from 5 V USB at under 3 W.
- Lens mount: the body is CS-mount and ships with a removable 5 mm C/CS adapter ring fitted, so C-mount lenses work as delivered.
- Filters: the sheet lists a 650 nm IR-cut filter and double-sided anti-reflection glass as standard fittings. The extracted text does not make clear which goes with the color or mono version, so confirm before ordering.
- I/O wire colors: green/yellow = GPO1 +/- (strobe output by default), white/brown = GPI1 +/- (trigger input by default), red/black = GPO2 +/-. Red and black are a signal pair here, not power.
- Capture can be continuous, software triggered or hardware triggered. The camera has a 128 MB frame buffer and 2 KB of user storage.
- Software: Windows XP to 10 drivers; Linux, ARM Linux and Android drivers are marked as customizable. Languages include C/C++, C# and Python. It follows USB3 Vision 1.0 and GenICam.
- Rated for 0 to 50 C in operation at 20 to 80% humidity without condensation. The data connector is listed as USB 3.0 Type B.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Features and full specification table |
| 2 | I/O wire colors and pin functions, spectrum chart, mechanical drawing in mm |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
