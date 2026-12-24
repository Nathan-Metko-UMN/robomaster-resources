# HerKules embedded training: DM-MC02 USB debugger starter in Rust (University of Hong Kong)

<!-- source: https://github.com/HKUAstar/embedded-training-template -->
<!-- section: learning/embedded-courses -->
<!-- about: Rust training template for the DM-MC02 (STM32H723VG): USB probe discovery demo, UART and CAN/control serial ports, and SWD chip ID reading. Not a full debug probe. -->

Training assignment template from HerKules for the DM-MC02 board, not robot code. Over one USB-C cable the board shows a CMSIS-DAP v2 demo interface and two serial ports, and reads a target chip's debug port ID over SWD. Trainees must fill in the pin and UART setup.

[Repository](https://github.com/HKUAstar/embedded-training-template) · Rust · HerKules (The University of Hong Kong) · license: not stated · last change 2026-11-10

## What you need

- DM-MC02 board (STM32H723VG, Cortex-M7)
- External debug probe supported by probe-rs, for the first flash
- USB-C data cable, separate board power while flashing, jumper wires
- Rust via rustup; toolchain and `thumbv7em-none-eabihf` target are set by `rust-toolchain.toml`
- `probe-rs-tools` (installed with cargo)
- Python 3 with `pyserial` for `host.py`
- Linux: probe-rs udev rules for access without sudo
- Optional: P16 adapter board to use UART8; UART7 is the alternative

## Build and run

1. Install the flasher with `cargo install probe-rs-tools --locked`, then install `pyserial` in a Python virtual environment.
2. Create your own repository with GitHub's "Use this template", clone it, and run `cargo build --locked`. It compiles before the TODOs are filled in.
3. In `src/wiring.rs`, choose two 3.3 V GPIOs for SWD (SWCLK as `Output`, initially low; SWDIO as `Flex`) and set up a UART at 115200 baud, 8N1, with interrupts and static buffers.
4. Remove any SWD loopback jumpers. Wire the external probe to P1 (P1.3 SWCLK, P1.4 SWDIO, plus GND), power the board separately, and check the probe with `probe-rs list`.
5. Flash with `cargo run --locked`. A silent terminal afterwards is normal because the firmware sends no RTT log; press Ctrl+C to exit.
6. Power off and unplug the probe. Wire the chosen SWD pins to P1 on the same board (two signal wires only), or to a second board with GND shared and separate power. Reconnect USB-C.
7. Find the ports with `python3 -m serial.tools.list_ports`. Run `python3 host.py CONTROL_PORT ping`, then `python3 host.py CONTROL_PORT swd` twice (IDs should match), then `ping` again.
8. Join the UART's TX and RX with a jumper and run `python3 host.py UART_PORT uart-loopback`, which compares the returned data byte by byte.

## Where things are

| Path | What is there |
|---|---|
| `src/wiring.rs` | The file trainees complete: SWD GPIOs and UART setup |
| `src/board.rs` | Clock (RCC), USB and CAN1 configuration |
| `src/dap_usb.rs` | CMSIS-DAP v2 USB enumeration and a few `DAP_Info` replies |
| `src/swd.rs` | GPIO timing for reading the DPIDR register over SWD |
| [`host.py`](https://github.com/HKUAstar/embedded-training-template/blob/main/host.py) | PC test script: ping, SWD ID and UART loopback |
| [`references/`](https://github.com/HKUAstar/embedded-training-template/tree/main/references) | Links to the board schematic and manual, plus GPIO and buffered UART examples |
| `.cargo/config.toml` | Makes `cargo run` flash the board through probe-rs |
| [`rust-toolchain.toml`](https://github.com/HKUAstar/embedded-training-template/blob/main/rust-toolchain.toml) | Pinned Rust toolchain and build target |
| [`memory.x`](https://github.com/HKUAstar/embedded-training-template/blob/main/memory.x) | At the top level; the README does not describe it |

## Good to know

- It cannot act as a real debug probe: the CMSIS-DAP interface only answers device discovery, so probe-rs cannot flash or debug a chip through it. The actual SWD read is triggered by the `SWD ID` command on the control serial port.
- Until the SWD pins are set in `src/wiring.rs`, `SWD ID` returns `ERR SWD_NOT_CONFIGURED`. USB enumeration can be tested before that.
- One serial port forwards raw UART bytes. The other accepts `PING`, `SWD ID` and CAN send/receive commands.
- CAN1 is preset to Classical CAN at 1 Mbit/s with an 80 MHz kernel clock and 75% sample point (prescaler 1, TSEG1 59, TSEG2 20, SJW 20). CAN FD and Linux SocketCAN are left as optional exercises.
- If the board already runs this firmware, `probe-rs list` also shows `DM-MC02 CMSIS-DAP Demo`. Select the external probe for flashing, for example with `--probe VID:PID`.
- The README mentions the STM32 USB DFU bootloader as another way to flash but gives no steps for it; the assignment uses an external probe.
- The README names no specific SWD pins (it suggests exposed PWM signal pins) and gives no measured results. Trainees submit `src/wiring.rs`, a pin table, test records and one setting they confirmed by measurement.
- No license is stated, so reuse terms are unclear. Ask the team before copying code.
- The README is in Chinese and refers trainees to a separate Lecture 0 on the HerKules training site for environment setup.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
