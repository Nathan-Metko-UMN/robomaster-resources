# RobStride motor OTA firmware update protocol over CAN

<!-- source: https://github.com/RobStride/Product_Information -->
<!-- section: embedded/drivers -->
<!-- about: CAN frame formats and Qt sample code for updating RobStride motor firmware, including resend handling. -->

A 7-page protocol note from motor maker RobStride's product information repository. It defines the CAN frames for updating motor firmware and walks through the sending side with Qt/C++ snippets. It is not tied to a RoboMaster season or robot.

[Chinese PDF](https://raw.githubusercontent.com/RobStride/Product_Information/main/OTA/OTA%E5%8D%8F%E8%AE%AE%E8%AF%B4%E6%98%8E.pdf) · [Repo](https://github.com/RobStride/Product_Information) · 7 pages · RobStride (motor manufacturer)

## Key points

- Frames use a 29-bit extended CAN ID and 8 data bytes: bits 28-24 hold the message type, bits 23-8 a 16-bit data field, and bits 7-0 the target ID. Start and info commands put the host ID in bits 15-8. Their replies swap the two, with the motor ID in bits 15-8 and the host ID in bits 7-0.
- Sequence: type 0 reads the motor's 64-bit MCU unique ID, type 11 starts the update, type 12 describes the file, type 13 carries data, and type 14 ends it. Wait for the motor's reply before each next step.
- The start frame must carry the 64-bit MCU ID obtained with type 0. The sample code uses 0xFD as the host CAN ID.
- The info frame holds the file size in bytes (bytes 0-3) and the packet count (bytes 4-7), low byte first. The sample rejects empty files and anything above 0x80000 bytes (512 KiB).
- Each data frame carries 8 bytes of the .bin file, with the packet index in the ID's data field. The last packet is padded with 0xFF.
- Update replies (types 11-14) report status in ID bits 23-16, where 0x00 means success. On failure, the sample reloads the packet counter from the first two reply bytes and resumes from there.
- Check before coding: the tables give the failure code as 0xF0, but the sample tests for 0x0F. The data-frame reply is listed as type 11, not 13, which may be a typo. The data-loop snippet also never sets the message type to 13, so set it yourself.
- The end frame differs too: the table describes packet position plus packet data, while the code sends 0 in the ID field and the total packet count in the data bytes.
- The sample waits 1 ms between data frames. The authors suggest adding a timeout: if replies stop for a long time, power-cycle the motor and start the update again.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Device ID request and update start frame |
| 2 | File info frame and data frame layout |
| 3 | Data frame reply and end frame |
| 3-4 | List of all CAN message types and the ID structure |
| 4-5 | Qt code: open file, send start and info frames |
| 6 | Qt code: data loop, resend and end frame |
| 6-7 | Timeout and power-cycle advice |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
