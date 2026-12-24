# Radar station wireless link: summary of referee protocol V1.2.0 (2026)

<!-- source: https://github.com/hulepeng0928/RoboMaster_radar_message -->
<!-- section: rules/referee-system -->
<!-- about: Short unofficial summary of how the 2026 radar station decodes opponent data, cracks jamming keys and triggers double damage. -->

Three-page unofficial digest, from the GitHub repo hulepeng0928/RoboMaster_radar_message, of the radar station parts of RoboMaster communication protocol V1.2.0. Dated early 2026; team not stated. Check numbers against the current official protocol.

[Chinese PDF](https://raw.githubusercontent.com/hulepeng0928/RoboMaster_radar_message/main/V1.2.0RoboMaster%E9%80%9A%E4%BF%A1%E5%8D%8F%E8%AE%AE_20260213231822.pdf) · [Repo](https://github.com/hulepeng0928/RoboMaster_radar_message) · 3 pages · 2026

## Key points

- The radar station link is one-way: a referee signal source transmits and the radar receives and decodes. Frames use the normal serial layout, with CRC8 on the header and CRC16 on the whole packet.
- Commands 0x0A01 to 0x0A05 carry opponent data and 0x0A06 is the jamming wave. Each is sent at up to 10 Hz with no retransmission, so a decoder must tolerate lost packets.
- 0x020E (1 byte, 1 Hz, server to radar) says which decisions are available now. Read it before trying to trigger double damage or change a key.
- Double damage is triggered through 0x0301 with sub-ID 0x0121. The command value starts at 0 and must rise by exactly 1 each time, or it is treated as invalid.
- Double damage applies to every opposing robot. A radar can earn at most 2 triggers and starts with none. Triggering during an active effect does not stack; the second runs after the first ends.
- The key command is 7 bytes: a type byte (1 = change own key, 2 = submit the opponent's cracked key) plus 6 ASCII letters or digits. After a type 2 submission, another within 10 s is ignored.
- Encryption level starts at 1 and tops out at 3. Submitting a correct opponent key, decoded from 0x0A06, raises your own level and makes your jamming wave harder to crack.
- Your own key can be changed only at match start and when your encryption level rises. The document's wording on what triggers that rise is inconsistent between pages 2 and 3, so confirm it in the official text.
- 0x020C (2 bytes, 1 Hz, server to radar) reports marking progress on opponent robots, including each robot's special mark status.
- To share positions, the radar sends 0x0305 at up to 5 Hz in centimeters for the operators' minimap. Custom clients get ID, x/y in meters, heading and mark status at 1 Hz over MQTT with Protobuf.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Radar wireless link basics and the 0x0A01 to 0x0A06 command range |
| 2 | Decision status 0x020E, double-damage trigger and key commands (0x0121) |
| 3 | Marking progress, encryption levels, key and double-damage logic, sharing data with operators and custom clients |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
