# CH9329 UART-to-USB Keyboard/Mouse Chip: Serial Protocol (XJTU Macro Keyboard, RM2025)

<!-- source: https://bbs.robomaster.com/article/769425 -->
<!-- section: embedded/drivers -->
<!-- about: Serial command reference for the CH9329 USB keyboard and mouse chip, used with XJTU's RM2025 operator macro keyboard. -->

Serial protocol manual for the CH9329 and CH9329F, chips that turn UART commands into USB keyboard, mouse or custom HID input. It is a chip reference, not a team design, shared with the RM2025 operator macro keyboard release from the Xi'an Jiaotong University team.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bb7b464370ed431485a1cc49aa6571ce1755144923742/CH9329%E8%8A%AF%E7%89%87%E4%B8%B2%E5%8F%A3%E9%80%9A%E4%BF%A1%E5%8D%8F%E8%AE%AE.pdf) · [Forum post](https://bbs.robomaster.com/article/769425) · 22 pages · Duxing, Xi'an Jiaotong University · 2025

## Key points

- Frame layout: header 0x57 0xAB, address (default 0x00), command, length, data, then a one-byte checksum. The checksum is the low byte of the sum of everything before it. The CH9329 carries up to 64 data bytes per frame.
- The external MCU is always the master. Wait up to 500 ms for a reply, then treat the command as failed. A normal reply uses the command code OR 0x80, an error reply uses the code OR 0xC0. Address 0xFF is broadcast and gets no reply.
- Defaults are 9600 baud, protocol mode, and a composite USB keyboard plus mouse. A gap of more than 3 ms between bytes ends the packet, so send each frame without pauses.
- Keyboard command 0x02 takes 8 bytes: a modifier bitmap, a fixed 0x00, then up to six key codes. That allows 8 modifiers plus 6 normal keys at once. A key stays pressed until you send an all-zero release frame.
- Worked example: press A with 57 AB 00 02 08 00 00 04 00 00 00 00 00 10, release with 57 AB 00 02 08 00 00 00 00 00 00 00 00 0C. These are handy for checking a first driver.
- Relative mouse command 0x05 takes 5 bytes: 0x01, buttons, X, Y, wheel. Moves are signed single bytes, so about 127 pixels per frame. The Y description repeats the left/right wording from X; the example shows positive Y moves down.
- Absolute mouse command 0x04 uses a 4096 x 4096 grid with the low byte first. Scale each target as 4096 x pixel / screen size before sending.
- Read settings with 0x08 and write them with 0x09 (50 bytes); changes apply only after the next power-up. Pulling the SET pin low forces protocol mode, so a chip in ASCII or transparent mode can still be configured.
- The CH9329F adds frames up to 512 data bytes, control of five GPIO pins, a multi-touch screen mode with six points, a no-sleep flag and firmware upgrade entry. Its special settings written with 0x14 are lost at power-off.
- Watch for a slip in the key table: code 0x2C is labelled left Ctrl, but in standard USB HID it is the space bar. Left Ctrl is 0xE0, also listed. The media key section also states 2 data bytes while its examples send 4.

## Where to look

| Pages | Topic |
|---|---|
| 3-4 | Communication modes, frame format, checksum |
| 4-5 | Table of all command codes |
| 6-7 | Chip status, normal keys and media keys, with examples |
| 7-10 | Absolute and relative mouse, with examples |
| 10 | Custom HID data |
| 10-12 | Reading and writing the 50-byte configuration |
| 13-14 | USB strings, factory reset, software reset |
| 14-18 | CH9329F extras: long HID frames, GPIO, special settings, touch |
| 19 | Error replies and status codes |
| 20-22 | Key code tables, including media keys |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
