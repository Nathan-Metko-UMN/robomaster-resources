# MasterPilot-CustomData: Protobuf custom-data protocol, RobotPilots (Shenzhen Univ.), 2026

<!-- source: https://github.com/SZURPVision/MasterPilot-CustomData -->
<!-- section: embedded/referee-ui -->
<!-- about: Protobuf-based protocol with C, C++ and C# code that slices messages into the referee system's 300-byte and 30-byte custom data; sending is documented for C and C++, receiving is not. -->

Protocol and C, C++ and C# code by RobotPilots (Shenzhen University) that splits Protobuf messages into slices to fit the referee system's custom data between a robot and the team's custom client. Sending is documented for C and C++; every receive section is marked TODO.

[Repository](https://github.com/SZURPVision/MasterPilot-CustomData) · C · RobotPilots (Shenzhen University) · 2026 · license: not stated · last change 2026-07-29

## What you need

- Referee system video link serial connection on the robot
- C: a Keil project with compile macro `PB_C99_STATIC_ASSERT`
- C++: CMake
- C#: the Nix package `customdata-core-csharp`, or the source referenced directly
- Protobuf message definitions (included in the repository)
- Development environment: Nix, optionally with direnv, and VS Code

## Build and run

1. C: run `git clone https://github.com/SZURPVision/MasterPilot-CustomData -b dist/embedded-src --depth=1`; update later with `git pull`.
2. Keil: add the `.c` files in `src` to the target, add only the top `include` folder to the header search path, and define `PB_C99_STATIC_ASSERT`.
3. C: include `masterpilot/customdata-embedded-encode.h` and the header for your robot, for example `masterpilot/proto/drone.h`.
4. C: set `transmission_unit` to 300 and `sender_id` to 0-7 in a `mp_pb_encoder_inst_t`. Implement `mp_pb_encode_data_put` (copy data, update CRC16) and `mp_pb_data_send` (serial send).
5. C: fill the message struct, set the `has_` flag of each field to send, then call `mp_pb_encode` with the matching `_fields` descriptor and an increasing package number.
6. C++: clone with `-b dev --depth=1` and add the folder to your CMake project. Include `masterpilot/customdata-protobuf-tx.hpp` and `masterpilot/proto/hero.pb.h`.
7. C++: create `masterpilot::customdata::TxEncoder<300>` with a sender ID and a send callback, then call `Push(msg)`. The callback must add the referee frame header.
8. To work on the repository itself: install Nix, then run `nix develop` (or `direnv allow`) in the repository folder and open it with `code .`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SZURPVision/MasterPilot-CustomData/blob/dev/README.md) | Slice format, data flow diagrams, C and C++ send examples, Nix setup (Chinese) |
| [`proto/`](https://github.com/SZURPVision/MasterPilot-CustomData/tree/dev/proto) | By its name, the Protobuf message definitions |
| [`src/`](https://github.com/SZURPVision/MasterPilot-CustomData/tree/dev/src) | Code that does the slicing and encoding |
| [`masterpilot/`](https://github.com/SZURPVision/MasterPilot-CustomData/tree/dev/masterpilot) | Project folder; contents not described in the README |
| [`test/`](https://github.com/SZURPVision/MasterPilot-CustomData/tree/dev/test) | By its name, tests; not described in the README |
| [`doc/`](https://github.com/SZURPVision/MasterPilot-CustomData/tree/dev/doc) | By its name, documentation; not mentioned in the README |
| [`CMakeLists.txt`](https://github.com/SZURPVision/MasterPilot-CustomData/blob/dev/CMakeLists.txt) | CMake entry point for C++ use |
| [`MasterPilot-CustomData.slnx`](https://github.com/SZURPVision/MasterPilot-CustomData/blob/dev/MasterPilot-CustomData.slnx) | Solution file, by its extension for the C# code |
| [`buf.gen.yaml`](https://github.com/SZURPVision/MasterPilot-CustomData/blob/dev/buf.gen.yaml) | By its name, code generation settings for the Buf Protobuf tool |
| [`flake.nix`](https://github.com/SZURPVision/MasterPilot-CustomData/blob/dev/flake.nix) | Nix development environment |

## Good to know

- Two links are covered: `CustomByteBlock`, robot to client, fixed 300 bytes at 50 Hz; and `CustomControl`, client to robot, fixed 30 bytes at 75 Hz.
- Each slice starts with a 4-byte little-endian header: package number 8 bits, slice number 8 bits, sender ID 3 bits, end-of-package flag 1 bit, payload length 12 bits. That leaves up to 296 or 26 bytes of payload.
- This header and payload replace the data struct given in the official protocol manual. The referee frame header and CRC16 tail still go around them, and your code must add both.
- Receive instructions are TODO for C, C++ and C#. The C# send section is also TODO and points to the main MasterPilot project for usage.
- The C example will not compile as printed: it has semicolons inside a struct initializer, an undeclared `inst`, and a CRC state pointer that is reassigned instead of written. The C++ example declares `encoder` but calls `sender`.
- Send no faster than 50 Hz; encoding may run faster. The README advises a blocking send, because the next slice can overwrite the buffer. Large messages, such as the hero's, need a bigger RTOS stack or a static struct.
- In C, fields without their `has_` flag are not encoded, so unused fields cost almost no bandwidth. In C++, the setter sets the flag for you.
- The C++ example sends an encoded camera frame in the hero message. The embedded controller only has to forward the finished block; it does not need to parse it.
- The authors forbid copying the files: pull the project with git, Nix or CMake so it can be updated. They also say to keep generated Protobuf types out of other program logic. No license is stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
