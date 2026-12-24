# Code tour: ARCC-2026-server-client: DJI's 2026 client on Linux, plus video link tools (Thornbots)

<!-- source: https://github.com/Thornbots/ARCC-2026-server-client -->
<!-- section: tools/referee-sim -->
<!-- about: Guides and tools for running DJI's 2026 RoboMaster client on Linux, with a camera overlay, H.265 video injection and controller link capture. -->

Guides, launch scripts and tools for running DJI's 2026 referee engine and client on Linux under Wine. The Python, C and C# code adds a camera overlay, feeds H.265 video into the client, and records its controller serial link. It is a set of bench experiments, not one program. Shell scripts and guides were not shown.

[Repository](https://github.com/Thornbots/ARCC-2026-server-client) · Thornbots (Rose-Hulman Institute of Technology) · 2026 · license: not stated · commit `0fad711` of 2026-09-04

## How it runs

1. Overlay: `rm-clientres.py` reads a Wine `user.reg` and prints the client's saved width and height. Its docstring says `fpv-overlay.sh` uses this to size the FPV pane.
2. Overlay: `fpv-layer.py` decodes `--device` (or a test pattern) with GStreamer and paints it with Cairo on a click-through layer-shell window. It redraws every 33 ms, and `SIGUSR1` shows or hides it.
3. Video by TCP, patch: `vtm-inject/Patcher/Program.cs` moves the `VtmShim` class into `RMClientAssist_SerialPort.dll` and replaces `CheckUSBPort` and `GetUSBConnenctStatus` in `RC150USBThread`.
4. Video by TCP, source: `vtm-inject/tcp_video_server.py` listens on port 9000 and loops a raw Annex-B H.265 file in 32768-byte chunks. It serves one client at a time.
5. Video by TCP, client side: `vtm-inject/VtmShim/VtmShim.cs` calls `StartDecodeThread` in `RC150.dll`, connects to the server, and passes each read to DJI's own `OnDataReceive` by reflection.
6. Video by fake USB: `vtm-inject/ffs_video_daemon.py` writes FunctionFS descriptors to `ep0`, then streams a file, stdin or TCP source to bulk-IN endpoint 0x81 through `ep1`. Start it while `gadget-up.sh` waits at its prompt.
7. Video by fake serial: `vtm-inject/pty_com20.py` links Wine's `com33` to a PTY and forwards bytes written to `/tmp/vtm-video.h265.fifo`. It prints whatever the client sends back.
8. Controller capture: `vtm-inject/rc_tap.py mitm` puts a PTY between Wine and the DJI controller, relays both ways, and writes `pc2rc.bin`, `rc2pc.bin` and `index.jsonl`. `--no-device` records client writes with no controller.
9. Controller decode: `vtm-inject/rc_decode.py` parses a capture with `rc_serial.parse`, then prints command counts and rates. `--diff` and `--compare` show which payload bytes change. Passive captures need `--dir rc2pc`.

## Read in this order

| File | What is there |
|---|---|
| [`SETUP-LINUX-WINE.md`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/SETUP-LINUX-WINE.md) | Guide for DJI's engine and client under Wine, per the library index. Text not shown. |
| [`SETUP-LINUX-NATIVE.md`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/SETUP-LINUX-NATIVE.md) | Guide for the open-source custom clients built natively, per the library index. Text not shown. |
| rm-launch.sh, run-rmmock.sh, run-rm26client.sh | Launch scripts, judging by their names. Contents not shown. |
| [`rm-clientres.py`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/rm-clientres.py) | Reads the client's saved render resolution from a Wine `user.reg`. |
| [`fpv-layer.py`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/fpv-layer.py) | Click-through camera overlay with crosshair, opacity setting and sway workspace tracking. `fpv-overlay.sh` goes with it (not shown). |
| [`vtm-inject/CONTINUE.md`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/vtm-inject/CONTINUE.md) | Notes that `VtmShim.cs` and `tcp_video_server.py` cite for the reasons behind the TCP approach. Text not shown. |
| [`vtm-inject/Patcher/Program.cs`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/vtm-inject/Patcher/Program.cs) | dnlib program that rewrites two methods in `RMClientAssist_SerialPort.dll`. |
| [`vtm-inject/VtmShim/VtmShim.cs`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/vtm-inject/VtmShim/VtmShim.cs) | TCP video receiver merged into the patched DLL. Logs to `vtm_shim.log`. |
| [`vtm-inject/tcp_video_server.py`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/vtm-inject/tcp_video_server.py) | Test server that loops an H.265 file for the shim. |
| [`vtm-inject/ffs_video_daemon.py`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/vtm-inject/ffs_video_daemon.py) | Fake VT03 USB video endpoint. Works with `gadget-up.sh` and `gadget-down.sh` (not shown). |
| vtm-inject/pty_com20.py, vtm-inject/ptymodem.c | Fake serial port for Wine, and an `ioctl` override that makes PTYs answer modem-control calls. |
| [`vtm-inject/rc_serial.py`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/vtm-inject/rc_serial.py) | Controller link basics: port search, 961200 baud setup, CRC tables, and the `Frame` and `parse` code for DJI DUSS V1 frames. |
| [`vtm-inject/rc_tap.py`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/vtm-inject/rc_tap.py) | Records the controller link in `mitm` or `passive` mode. Part of this file was cut from the source shown. |
| [`vtm-inject/rc_decode.py`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/vtm-inject/rc_decode.py) | Offline decoder and byte comparison for captures. See also `RC-CAPTURE.md` and `RC-FINDINGS.md` (not shown). |
| [`vtm-inject/frame_crc.py`](https://github.com/Thornbots/ARCC-2026-server-client/blob/0fad71156c822f0c8c2a2064d37edf86892ee17f/vtm-inject/frame_crc.py) | Appends or checks the CRC-16 trailer of the 2026 video serial frame. |
| vtm-inject/comtest.c, serialstream.c, devtest.c, smprobe.c | Small Windows probes for COM ports, DJI's `DeviceInfo.dll` and the client's shared-memory video frames. |

## To run it on your robot

- Wine prefix: `rc_tap.py` defaults to `~/.local/share/wineprefixes/rm-champion` and accepts `--prefix`. `pty_com20.py` has the same path fixed in the code.
- COM number: `rc_tap.py` uses COM33 unless `--com` is given. `pty_com20.py` and `serialstream.c` have COM33 fixed in the code.
- Controller USB ID: `RC_VID` = `fff0` and `RC_PID` = `0008` in `rc_serial.py` come from the author's bench. Check yours, or pass `--port` to `rc_tap.py`.
- Video server address: set `VTM_SHIM_ENDPOINT`, or put one `host:port` line in `vtm_shim.cfg` in the app's base directory. The default is 127.0.0.1:9000.
- Test clip: `tcp_video_server.py` loads `test.h265` by default and sets its pace as if the clip lasts 10 s. Change the `10.0` in `serve_one` for a clip of another length.
- Overlay: give `fpv-layer.py` your `--x`, `--y`, `--w`, `--h`, `--device` and, for several monitors, `--out-x` and `--out-y`. `--workspace` works only with sway.
- Client version: `Program.cs` and `VtmShim.cs` look up DJI classes, methods and fields by name. If a client update renames them, the patch or the shim will fail.

## Worth reusing

- `rc_serial.py`: DUSS V1 frame parser with CRC8 and CRC16, and a Linux serial opener for any baud rate. Standard library only.
- `frame_crc.py`: `trailer()` computes the video serial CRC-16 (polynomial 0x8408, initial value 0x3692). Standard library only.
- `fpv-layer.py`: click-through video overlay for other programs. Needs GTK 3, GtkLayerShell, GStreamer, Cairo and a compositor with wlr-layer-shell.
- `rc_decode.py`: `diff_report` and `compare` help find control bytes in an unknown protocol. Needs `rc_serial.py` and captures in the `rc_tap.py` format.
- `ptymodem.c`: `ioctl` override that lets Wine open a PTY as a serial port. Needs only the C library and Linux headers.
- `ffs_video_daemon.py`: example of a one-endpoint USB gadget in Python. Needs FunctionFS mounted and a USB device controller.

## Watch out

- Crash: `rc_tap.py` writes event lines without a `dir` key to `index.jsonl`, but `load_index` in `rc_decode.py` reads `record["dir"]` on every line. Every capture from a real controller has at least a `link-up` event line.
- `pty_com20.py` links `com33`, not COM20 as its name says. It deletes any existing `com33` link and never restores it.
- `ffs_video_daemon.py` can lose video data: it does not resend the rest after a short write, and it drops the whole chunk on `EAGAIN`.
- The TCP path needs a modified DJI DLL. Keep the original file. The source shown does not say whether a patched client is allowed at events, so check the rules first.
- `tcp_video_server.py` and the `tcp listen` mode of `ffs_video_daemon.py` listen on 0.0.0.0 with no authentication, so any machine on the network can connect.
- Wine resets its COM links at start-up. `rc_tap.py` keeps restoring its own link while it runs, but `pty_com20.py` sets the link only once.
- CRC start values differ per link in `CRC_SEEDS`: `generic`, `video` and `student`. With the wrong set, `rc_decode.py` finds no valid frames.
- The library index lists no license, and the README text was empty in the source provided. Ask Thornbots before you reuse code.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
