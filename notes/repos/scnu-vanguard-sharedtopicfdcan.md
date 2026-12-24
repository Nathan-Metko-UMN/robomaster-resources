# SharedTopicFDCAN: CAN-FD topic bridge for XRobot/LibXR, SCNU Vanguard, season 2026

<!-- source: https://github.com/SCNU-Vanguard/SharedTopicFDCAN -->
<!-- section: embedded/drivers -->
<!-- about: C++ module for XRobot/LibXR that shares up to 8 topics each way between two boards over CAN-FD, up to 252 B per packet, with stale-data handling and a diagnostic command. -->

A single-header C++ module by VANGUARD (South China Normal University, Foshan Campus) that mirrors LibXR topics between two boards over CAN-FD, in both directions. It is not tied to one robot; the example config carries sentry, chassis and launcher topics. The protocol is fully documented, but no test results are given.

[Repository](https://github.com/SCNU-Vanguard/SharedTopicFDCAN) · C++ · VANGUARD (South China Normal University, Foshan Campus) · 2026 · license: Apache-2.0 · last change 2026-12-06

## What you need

- XRobot/LibXR firmware project (LibXR is the only listed module dependency; no version given)
- A CAN-FD peripheral with flexible data rate and 64 B payloads on each board, e.g. `fdcan3`
- LibXR `FDCAN` and `RamFS` instances from the board support code
- Heap available at startup: slot pools are allocated with `new` in the constructor

## Build and run

1. Add `SCNU-Vanguard/SharedTopicFDCAN` to the `modules` list of your XRobot YAML config, with an `id` such as `canfd_bridge`.
2. Set `fdcan` (e.g. `fdcan3`), `ramfs`, and a `name` that becomes the suffix of the diagnostic command.
3. Choose `tx_base_id` and `rx_base_id`: different values, each aligned to `0x40`. Defaults are `0x100U` and `0x140U`. The other board needs the two swapped (inferred from the ID scheme).
4. List outgoing topics in `tx_topics` as name, slot 0 to 7, minimum period in ms, e.g. `{"chassis_cmd", 1, 10}`. List incoming names in `rx_topics`.
5. Create all listed topics in their own modules before `SharedTopicFDCAN` is constructed.
6. Keep `stale_timeout_ms` at its default of 20 or adjust it. It applies to waiting transmissions and to incomplete received packets.
7. On the target, run the RamFS command `shared_fdcan:<name>` to see online state, data age, and counters for traffic, full queue, overwrites, timeouts and drops.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SCNU-Vanguard/SharedTopicFDCAN/blob/master/README.md) | Bilingual Chinese and English: frame format, TX and RX paths, constructor parameters, YAML example |
| [`SharedTopicFDCAN.hpp`](https://github.com/SCNU-Vanguard/SharedTopicFDCAN/blob/master/SharedTopicFDCAN.hpp) | The only C++ source file in the list, so the module implementation |
| [`CMakeLists.txt`](https://github.com/SCNU-Vanguard/SharedTopicFDCAN/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`.github/`](https://github.com/SCNU-Vanguard/SharedTopicFDCAN/tree/master/.github) | GitHub configuration; contents not shown |
| [`LICENSE`](https://github.com/SCNU-Vanguard/SharedTopicFDCAN/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README has a full English version of every section, so no translation is needed to use it.
- Limits: 8 transmit slots, 8 receive reassembly slots, and 252 B per packed topic packet (4 frames of 63 B data plus 1 metadata byte each).
- Each direction occupies 64 standard 11-bit IDs: base ID, 3-bit slot, 3-bit chunk index. Keep other devices on the bus out of both ranges. Several bridges can coexist with separate base IDs.
- Slots are served in fixed order from 0 to 7, so put the most urgent topic in slot 0. Each slot can have its own minimum send period.
- Only the latest value is kept: a new message overwrites one still waiting, and data older than the timeout is dropped. The README describes no acknowledgement or resend of lost frames, so do not use it for data that must arrive.
- Frames of one packet may arrive out of order. The receiver checks duplicates and exact packet length, and a new 5-bit sequence number resets the slot. If the TX queue is full, sending resumes at the same chunk.
- The CAN receive callback checks ID range and frame length, then pushes frames into a lock-free ring buffer. Separate RX and TX threads do reassembly and sending.
- Not stated: supported boards or MCUs, bit rates, thread stack sizes and priorities, RAM use, measured latency or bus load, and build or flash steps.
- The repository was created 2026-12-05 and last changed 2026-12-06, with 0 stars, so expect little outside use. Apache-2.0 requires keeping the license and notices when redistributing.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
