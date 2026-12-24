# SharedTopicClient: XRobot/LibXR module that sends several topics over one UART

<!-- source: https://github.com/xrobot-org/SharedTopicClient -->
<!-- section: embedded/frameworks -->
<!-- about: LibXR C++ module that packs several topics with their timestamps and sends them over one UART to a peer running SharedTopic; packets are dropped when slots or the write queue are full. -->

A C++ firmware module from xrobot-org for projects built on LibXR. It subscribes to a list of topics, packs each publication with its timestamp and sends it over a UART. The peer runs the matching SharedTopic module to parse and republish the data. It is not tied to one robot type.

[Repository](https://github.com/xrobot-org/SharedTopicClient) · C++ · license: Apache-2.0 · last change 2026-12-08

## What you need

- LibXR (no version stated)
- One UART with a writable write port, connected to the receiver
- The SharedTopic module on the receiving side
- The `xrobot` command-line tool, if you add the module the way the README shows

## Build and run

1. Run `xrobot instance add xrobot-org/SharedTopicClient` to write an instance into the configuration.
2. Set `uart` to the name of a UART that the board support package registered with `XR_REGISTER`. The README example uses `usb_otg_hs_cdc`.
3. Set `topic_configs` to the topics to forward, for example `'{"ahrs_quaternion"}'`. An item is a topic name (domain `libxr_def_domain`) or a `{topic, domain}` pair.
4. Set `slot_count`, the number of pending packet slots shared by all topics. It must be greater than 0; the default is 16.
5. In `modules:`, list the instances that create the forwarded topics before this one, or have the board support package create those topics.
6. Set up `SharedTopic` on the peer so it parses the stream and publishes the topics in its own domain.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/SharedTopicClient/blob/master/README.md) | Purpose, timestamp handling, constructor parameters and a YAML configuration example, in Chinese and English |
| [`SharedTopicClient.hpp`](https://github.com/xrobot-org/SharedTopicClient/blob/master/SharedTopicClient.hpp) | The only C++ source file listed at the top level |
| [`CMakeLists.txt`](https://github.com/xrobot-org/SharedTopicClient/blob/master/CMakeLists.txt) | CMake build file for the module |
| [`LICENSE`](https://github.com/xrobot-org/SharedTopicClient/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- The README is already bilingual: every section has English text next to the Chinese.
- This module only sends. Receiving needs the separate SharedTopic module; for two-way traffic, plan a sender and a receiver on each side.
- Data can be lost. A new packet is dropped when no slot is free, and a packet is also dropped when the UART write port is busy or its queue is full. The README describes no retransmission.
- All topics share the same slots, so one high-rate topic can cause drops on the others. Each slot is sized for the largest packed topic, so RAM use grows with `slot_count` times that size.
- A topic that does not exist when the module is constructed logs `Topic not found` and then enters the LibXR fatal error handler, in both debug and release builds.
- The largest packed size (payload plus `Topic::PACK_BASE_SIZE`) must fit in the UART write port capacity.
- The original LibXR message timestamp travels in the packet and is reused by the peer, so payloads need no timestamp field of their own. The README does not mention synchronizing the clocks of the two devices.
- The README gives no throughput, latency or drop-rate measurements, no tested boards or baud rates, and no build or flash steps.
- Licensed under Apache-2.0. Created 2025-05-10, last changed 2026-12-08.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
