# XRobot DurationStatistics: C++ library that times code scopes in LibXR modules

<!-- source: https://github.com/xrobot-org/DurationStatistics -->
<!-- section: embedded/tools -->
<!-- about: Small C++ library for LibXR modules that times code scopes and reports count, average, minimum and maximum in microseconds, safe across threads but not for interrupts. -->

Header-based C++ library from xrobot-org that measures how long a code scope takes in a LibXR/XRobot module and keeps sample count, average, minimum and maximum in microseconds. It is not tied to any robot type and does not run as a module on its own.

[Repository](https://github.com/xrobot-org/DurationStatistics) · C++ · XRobot · license: Apache-2.0 · last change 2026-12-02

## What you need

- LibXR (uses Mutex, Timebase, MicrosecondTimestamp)
- An XRobot module that includes the library
- No specific hardware

## Build and run

1. In the manifest of your module's header, add to `depends`: `- id: xrobot-org/DurationStatistics` with `ref: same-or-dev`. This pulls the library into the project.
2. Add `#include "DurationStatistics.hpp"` to your module.
3. Declare one member per measured location, for example `XRobot::DurationStatistics detect_duration_;`. The constructor takes no parameters.
4. At the start of the scope to time, write `auto measurement = detect_duration_.Measure();`. The duration is recorded when `measurement` is destroyed at the end of the scope.
5. In your module's `OnMonitor()`, call `GetSummary()` for totals since construction, or `GetSummaryAndReset()` for figures per monitor period.
6. Print or log `sample_count`, `average_us`, `minimum_us` and `maximum_us` yourself; the library produces no output.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xrobot-org/DurationStatistics/blob/master/README.md) | Purpose, API and usage example, in Chinese and English |
| [`DurationStatistics.hpp`](https://github.com/xrobot-org/DurationStatistics/blob/master/DurationStatistics.hpp) | The header that using modules include |
| [`CMakeLists.txt`](https://github.com/xrobot-org/DurationStatistics/blob/master/CMakeLists.txt) | CMake build file |
| [`LICENSE`](https://github.com/xrobot-org/DurationStatistics/blob/master/LICENSE) | Apache-2.0 license text |

## Good to know

- Call it from task context only, not from interrupts: recording and reading are synchronized with a LibXR `Mutex`.
- Several threads can record into one collector while a monitor thread reads it. The four summary fields always come from the same consistent snapshot.
- The end time is read before the lock is taken, so waiting for the lock does not inflate the measured duration.
- Only count, average, minimum and maximum are reported, as `uint64_t`. There is no documented histogram, percentile or standard deviation. The average is an integer division, so fractions of a microsecond are lost.
- All fields are 0 when nothing has been recorded, so check `sample_count` before reading a 0 as a fast result.
- The collector and the measurement object cannot be copied or moved, and a measurement must end before its collector is destroyed.
- The README gives no standalone build steps, supported boards, LibXR version or figures for the overhead of a measurement.
- Licensed under Apache-2.0. The repository was created 2026-08-18 and last changed 2026-12-02.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
