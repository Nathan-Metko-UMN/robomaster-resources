# OmniX VTLink: Python SDK for VT02/VT12 and VT03/VT13 video links (season 2027)

<!-- source: https://github.com/MiSAKASiRiN/vtlink -->
<!-- section: embedded/referee-ui -->
<!-- about: Python SDK that reads VT12 and VT13 video link receivers over USB and exchanges data without the official client, for debugging only under 2027 rules. -->

Python SDK by an OmniX developer (Sirin) that reads video from a VT12 or VT13 video link receiver over USB and exchanges data with the robot, without the official RoboMaster client. Version 1.0.0, with offline samples, tests and tools. Meant for debugging, not matches.

[Repository](https://github.com/MiSAKASiRiN/vtlink) · Python · OmniX Team (XJTLU Entrepreneur College, Taicang) · 2027 · license: CC BY-NC-ND 4.0 · last change 2026-11-16

## What you need

- Python 3.10+ for the protocol layer
- VT02 transmitter with VT12 receiver (USB `2CA3:001F`), or
- VT03 transmitter with VT13 receiver (USB `2CA3:1020`)
- Windows, Linux or macOS computer
- Optional video and serial packages from `requirements.txt`
- Host serial port at 961200 baud, 8N1, no flow control

## Build and run

1. Without hardware or extra packages, generate protocol frames from the repository root: `python3 -m vtlink frames --family vt12 --channel 3` or `python3 -m vtlink frames --family vt13`.
2. Run the offline packet example: `python3 examples/offline_packets.py`.
3. Run the tests and file check: `python3 -m unittest discover -s tests -v`, then `python3 tools/verify_integrity.py`.
4. For video and serial, create an environment: `python3 -m venv .venv`, then `.venv/bin/python -m pip install -r requirements.txt`. On Windows the interpreter is `.venv\Scripts\python.exe`.
5. List serial ports: `.venv/bin/python -m vtlink ports`.
6. With VT12, start the receiver and the SDK first, then power the transmitter, so the decoder gets SPS/PPS and an IDR frame.
7. Follow the quick start, file 01 in `docs/`, for the video steps on each platform. The README does not give the preview commands.
8. To use the protocol module in another project, run `python -m pip install .`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/MiSAKASiRiN/vtlink/blob/main/README.md) | Overview, hardware table and first commands (Chinese) |
| [`docs/`](https://github.com/MiSAKASiRiN/vtlink/tree/main/docs) | Six Chinese guides: quick start, hardware interfaces, video, protocol, SDK API, troubleshooting |
| [`vtlink/`](https://github.com/MiSAKASiRiN/vtlink/tree/main/vtlink) | Importable protocol SDK; the public API only builds and parses bytes |
| [`tools/`](https://github.com/MiSAKASiRiN/vtlink/tree/main/tools) | Video tools for both generations, integrity check, offline validation |
| [`examples/`](https://github.com/MiSAKASiRiN/vtlink/tree/main/examples) | Offline packets, serial listening, status query, keyframe request |
| [`profiles/`](https://github.com/MiSAKASiRiN/vtlink/tree/main/profiles) | Machine-readable device parameters |
| [`samples/`](https://github.com/MiSAKASiRiN/vtlink/tree/main/samples) | H.264 and HEVC samples for offline checks |
| [`tests/`](https://github.com/MiSAKASiRiN/vtlink/tree/main/tests) | Fixed vectors, CRC, split-packet and boundary tests |
| [`validation/`](https://github.com/MiSAKASiRiN/vtlink/tree/main/validation) | Offline validation results for this release |
| [`COMPONENTS.md`](https://github.com/MiSAKASiRiN/vtlink/blob/main/COMPONENTS.md) | Package modules and runtime dependencies |

## Good to know

- The author says 2027 rules do not let a custom client talk to the video link directly; data must pass through the official client. Do the final check of a custom client that way.
- VT12 appears as a USB network adapter (RNDIS) and sends H.264 over UDP port 8080 with an 8-byte prefix per the README table. The sample is 1280x720.
- VT13 sends a continuous HEVC stream on USB interface 0, bulk endpoint `0x81`, with no extra header. The sample is 1920x1080; other sizes were also recorded.
- Custom data to the robot is 30 bytes: command `0x0302` on VT12 and `0x0311` on VT13, the latter through `vt13_custom()`. Your application defines what the bytes mean.
- No working keyframe request was found for VT12, so joining mid-stream can give no picture or a damaged one until SPS/PPS and an IDR frame arrive. The VT13 preview tool requests keyframes over serial.
- The interfaces were worked out by treating the receiver as a black box. The author provides many functions as is and warns they may be incomplete.
- VT02/VT12 is retired, and the README says an offline transmitter protocol was officially released. The author's team uses the old link, this SDK and a "Switch" (not explained) to drive a retired infantry with live video at visits.
- No license is stated, so ask the author before reusing or redistributing the code.
- This note is based on the README and top-level file list. The code and guides were not read, and nothing was run.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
