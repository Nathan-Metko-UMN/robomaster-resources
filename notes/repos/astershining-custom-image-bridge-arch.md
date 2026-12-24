# custom_image_bridge: hero gimbal-board video bridge, USB H.264 to VT03 (2026)

<!-- source: https://github.com/asterShining/custom_image_bridge_arch -->
<!-- section: embedded/referee-ui -->
<!-- about: STM32F407 C module and design notes for sending a hero robot's H.264 camera video through the VT03 video link as 300-byte 0x0310 packets. -->

One STM32F407 C module plus architecture notes for a hero robot. The gimbal board takes an H.264 stream from the onboard computer over USB, cuts it into 300-byte 0x0310 packets and sends them by UART to the VT03 video link. It is an excerpt, not a full firmware project. Team not stated.

[Repository](https://github.com/asterShining/custom_image_bridge_arch) · C · 2026 · license: not stated · last change 2026-07-18

## What you need

- STM32F407 board (called the C board) as gimbal controller
- FreeRTOS on the gimbal board
- VT03 video link module, connected by UART
- Onboard computer (Jetson or x86) with a camera, encoding with x264
- USB cable from onboard computer to gimbal board, used as a serial port
- About 35 KB of free RAM for buffers
- Operator PC client that subscribes to the video data over MQTT

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/asterShining/custom_image_bridge_arch/blob/main/README.md) | Architecture notes in Chinese: the three-hop data path, packet format, buffer sizes, fault recovery and an alternative design |
| [`gimbal/modules/custom_image_bridge.c`](https://github.com/asterShining/custom_image_bridge_arch/blob/main/gimbal/modules/custom_image_bridge.c) | The bridge module, 623 lines per the README: USB receive, buffering, 300-byte slicing, 0x0310 framing, UART send |
| [`gimbal/modules/custom_image_bridge.h`](https://github.com/asterShining/custom_image_bridge_arch/blob/main/gimbal/modules/custom_image_bridge.h) | Header for the module, 21 lines per the README |

## Good to know

- Only the bridge module is here. The README names three related projects that are not included: Pacific_doorlock_sniper (camera and encoder), Basic_Third_Hero (gimbal firmware) and Robomaster_Aurora_Client (operator display).
- No build, flash, wiring or configuration steps are given. Expect to fit the two files into your own STM32F407 firmware and check their dependencies in the source.
- The 0x0310 channel carries 300 bytes per packet at up to 50 Hz, so 15 KB/s or about 120 kbps. The onboard computer compresses video to about 112 kbps to fit.
- Buffers total about 35 KB: a USB receive queue of 12 x 2048 bytes, a 6144-byte raw stream buffer and a send queue of 16 x 300 bytes.
- RAM is the main limit. Larger buffers in an early version ran the board out of memory, and the gimbal board still sits at about 89% RAM use with the current sizes.
- Fault handling: buffers are cleared after 1 s without USB data, a UART send stuck for over 120 ms is reset, full buffers drop the oldest data, and slicing resumes at the next keyframe position after a break.
- The author suggests a cleaner design: let the onboard computer build the 0x0310 packets and send them straight to the VT03 by UART or USB, leaving the gimbal board to control only. No code for this is included.
- The operator client never connects to the gimbal board. The referee system server publishes the packets on an MQTT topic, and the client rebuilds the stream and waits for a keyframe before decoding.
- No license is stated. The README gives no measured latency, frame rate, resolution or packet loss.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
