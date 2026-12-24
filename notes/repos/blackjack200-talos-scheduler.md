# Talos Scheduler: C++23 data-driven task scheduler from the Talos vision framework (2026)

<!-- source: https://github.com/Blackjack200/talos-scheduler -->
<!-- section: tools/other -->
<!-- about: C++23 scheduler library that runs vision steps as fixed-rate threads or data-triggered TBB tasks and checks the data-flow graph before start; scheduler only, no vision code. -->

A C++23 library that runs steps such as camera, detector and tracker as fixed-rate threads or data-triggered tasks. GitHub user Blackjack200 extracted it from the talos-cpp vision framework. It holds only the scheduling runtime: no detector, camera driver or robot code. Team and robot type are not stated.

[Repository](https://github.com/Blackjack200/talos-scheduler) · C++ · 2026 · license: MIT · last change 2026-03-26

## What you need

- C++23 compiler with std::expected
- CMake 3.25 or newer
- Intel TBB 2021.9 or newer
- spdlog 1.12 or newer
- nlohmann/json 3.11 or newer
- magic_enum 0.9 or newer
- x86-64 or ARM64 computer (the memory model is described for both)

## Build and run

1. Easiest route: in your `CMakeLists.txt`, use `FetchContent_Declare` with `GIT_REPOSITORY https://github.com/Blackjack200/talos-scheduler` and `GIT_TAG master`, then `FetchContent_MakeAvailable(talos_scheduler)`.
2. Or copy the repository into your project and call `add_subdirectory(3rdparty/talos-scheduler)`.
3. Or install it: `cmake -B build -DCMAKE_BUILD_TYPE=Release`, `cmake --build build -j`, `cmake --install build --prefix /usr/local`, then use `find_package(talos_scheduler REQUIRED)`.
4. Link your program: `target_link_libraries(your_target PRIVATE talos::scheduler)`.
5. Include `scheduler/scheduler.hpp` and `scheduler/system/components.hpp`. Create a `World` and a `Scheduler`, and define an empty struct as the tag for each channel.
6. Register each step with `scheduler.add_system`. Use `fixed_rate<30, 0, 0>` for a 30 Hz thread on CPU 0; with no policy the step runs in the TBB pool when its input is written.
7. Call `scheduler.build()` and handle the returned error, then call `scheduler.run()`, which blocks until `stop()`.
8. To inspect the graph and timing, call `print_mermaid_wake_chains()`, `print_mermaid_execution_levels()`, `print_stats()` or `get_stats_json()`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Blackjack200/talos-scheduler/blob/master/README.md) | Channel types, execution policies, build checks and code samples (in Chinese) |
| [`examples/`](https://github.com/Blackjack200/talos-scheduler/tree/master/examples) | Example code; contents not listed in the material reviewed |
| [`src/`](https://github.com/Blackjack200/talos-scheduler/tree/master/src) | Library source |
| [`CMakeLists.txt`](https://github.com/Blackjack200/talos-scheduler/blob/master/CMakeLists.txt) | Main build file |
| [`cmake/`](https://github.com/Blackjack200/talos-scheduler/tree/master/cmake) | CMake support files |
| [`LICENSE`](https://github.com/Blackjack200/talos-scheduler/blob/master/LICENSE) | MIT license text |

## Good to know

- `build()` rejects dependency cycles, two writers on one channel, two readers on an `spsc` channel, reads with no writer, compute steps nothing can wake, and more than 64 compute steps.
- Channels: `spsc` is one writer to one reader through a lock-free triple buffer; `spmc` is one writer to many readers with a read-write spinlock; `local` is private state for one step.
- `res` and `res_mut` shared resources have no locking. Your code must make access safe, so the no-data-race claim does not cover them.
- `fixed_rate` wakes downstream steps after each run. `fixed_rate_silent` does not, which suits fast sources such as a 500 Hz IMU. Both take frequency, CPU number and priority as template arguments.
- The channel layout is frozen after `build()` succeeds. Channels cannot be added or removed while running.
- A ROS2-style layer in `scheduler/rclcompat/node.hpp` offers `Node`, publishers, subscriptions and wall timers. The README does not show message exchange with real ROS2 nodes.
- The README claims low overhead but gives no latency or throughput figures. Measure on your own computer with the built-in latency histogram.
- The README names no tested operating system or compiler version and does not explain how to build or run the examples.
- MIT license. The repository was created and last changed on 2026-03-26, and the suggested `GIT_TAG master` is not a fixed version, so pin a commit.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
