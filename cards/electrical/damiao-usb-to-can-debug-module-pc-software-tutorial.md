# Damiao USB-to-CAN debug module: PC software tutorial

<!-- source: https://github.com/lxhai0621/USBCAN_M3508 -->
<!-- section: electrical/debug-tools -->
<!-- about: Short guide to Damiao's USB-to-CAN module and PC software: wiring, serial settings, sending CAN frames and checking bus load. -->

A 9-page user guide for the PC program that drives Damiao Technology's USB-to-CAN debug module, used to send and watch CAN frames for motors, gyros and similar devices. The PDF comes from lxhai0621's USBCAN_M3508 repository, a Python driver for running the DJI M3508 motor through this module. The PDF names no author.

[Chinese PDF](https://raw.githubusercontent.com/lxhai0621/USBCAN_M3508/main/USB%E8%BD%ACCAN%E8%BD%AF%E4%BB%B6%E4%BD%BF%E7%94%A8%E6%95%99%E7%A8%8B.pdf) · [Repo](https://github.com/lxhai0621/USBCAN_M3508) · 9 pages

## Key points

- The software only works with Damiao's own USB-to-CAN module. The guide points to the vendor's Gitee repository for the program (version 2.0.0.3 at the time of writing) and to a Taobao listing for the hardware.
- Use a USB-A to Type-C cable that carries data, not a charge-only one, and install the CH340/CH341 serial driver on the PC first.
- The module's CAN port is a GH1.25 2-pin connector. Make an adapter cable or board to suit your device, and wire CAN_L to CAN_L and CAN_H to CAN_H.
- Serial port settings: 921600 baud, 8 data bits, no parity, 1 stop bit; leave them at default. If the COM port is missing, refresh the list or check the driver. A blinking red/green status at bottom left means the port is open.
- CAN bitrate defaults to 1000 kbps and must match the device. A new value only takes effect after you press the set button.
- Frame ID and the 8 data bytes are entered in hex. You can choose standard or extended frames, and data or remote frames, to match the device's protocol.
- For repeated sends you set the count and the interval. Optional auto-increment raises the frame ID or the data by 1 each time; data counts up from the first byte and carries into the second after FF.
- If a send is reported as failed, check the serial link, the CAN wiring order and the receiving device. Replies from the device appear in the same window with their parameters.
- The module also has a GH1.25 3-pin UART port (GND to GND, RXD and TXD crossed), and the software can show live CAN bus load.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Purpose and software download |
| 2-3 | Module, cable, driver and CAN connector |
| 4-6 | Main window, serial port setup, connection status |
| 6-8 | CAN bitrate, frame ID, data, repeat and frame type settings |
| 8 | Send/receive window, failure checks, UART port |
| 9 | CAN bus load display |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
