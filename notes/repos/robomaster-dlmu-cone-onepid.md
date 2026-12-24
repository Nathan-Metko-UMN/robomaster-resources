# OnePID: C++20 PID controller library for Zephyr and standard C++, C.ONE (Dalian Minzu)

<!-- source: https://github.com/RoboMaster-DLMU-CONE/OnePID -->
<!-- section: embedded/frameworks -->
<!-- about: C++20 PID library from C.ONE (Dalian Minzu University) with positional, incremental and cascaded control, filters and limits, for Zephyr or plain CMake projects. -->

A small C++20 PID library by team C.ONE of Dalian Minzu University for embedded and real-time control. It offers positional and incremental PID, optional filters and limits, and multi-stage cascades. It is a generic building block, not tied to one robot; the README mentions no motor or board drivers.

[Repository](https://github.com/RoboMaster-DLMU-CONE/OnePID) · C++ · C ONE (Dalian Minzu University) · license: BSD-3-Clause per GitHub; README says ISC · last change 2026-08-28

## What you need

- CMake 3.25 or newer
- C++20 compiler: GCC 10+, Clang 10+ or MSVC 2019+
- Optional: Zephyr RTOS toolchain (version not stated)

## Build and run

1. Build with defaults: `mkdir build`, `cd build`, `cmake ..`, `cmake --build .`
2. Build the example: `cmake -DONE_PID_BUILD_EXAMPLES=ON ..`, then `cmake --build .`
3. Build the unit tests: `cmake -DONE_PID_BUILD_TESTS=ON ..`, then `cmake --build .`
4. In code, include `<one/PID/PidController.hpp>` and use namespace `one::pid`.
5. Fill a `PidParams<float>` with `.Kp`, `.Ki`, `.Kd` and any limits, then create `PidController<Positional, float> pid(params)`.
6. Call `pid.compute(target, measurement)` in each control cycle and use the returned output.
7. For a cascade, build one `PidConfig` per stage, pass them to `PidChain chain(conf1, conf2)`, then call `chain.compute(10.0f, 2.0f, 5.0f)` as in the README.

## Where things are

| Path | What is there |
|---|---|
| `include/one/PID/PidController.hpp` | Main PID controller class; algorithm and data type are template parameters |
| `include/one/PID/PidParams.hpp` | Parameter struct: gains, output cap, deadband, integral limit, filter time constants |
| `include/one/PID/PidConfig.hpp` | Configuration template that pairs parameters with features such as WithDeadband |
| `include/one/PID/PidChain.hpp` | Cascaded controllers built from several configurations |
| `include/one/PID/DeltaT.hpp` | Timer helper that returns the time between two calls in milliseconds |
| `include/one/PID/Arithmetic.hpp` | C++20 concept limiting template types to integers or floating point |
| `examples/PIDController.cpp` | Usage example |
| [`CMakeLists.txt`](https://github.com/RoboMaster-DLMU-CONE/OnePID/blob/main/CMakeLists.txt) | Build setup, with options for examples and tests |
| [`zephyr/`](https://github.com/RoboMaster-DLMU-CONE/OnePID/tree/main/zephyr) | Zephyr integration files |
| [`west.yml`](https://github.com/RoboMaster-DLMU-CONE/OnePID/blob/main/west.yml) | Manifest for Zephyr's west tool |

## Good to know

- Extra features are chosen at compile time through template arguments; the README shows `WithDeadband` and `WithOutputFilter`. Setting a parameter may not be enough without its matching feature, so check the headers.
- The README does not explain the arguments of `chain.compute(10.0f, 2.0f, 5.0f)`. Check `PidChain.hpp` for which value is the target and which measurement belongs to which stage.
- Time steps are measured automatically by `DeltaT` in milliseconds. Check how the controller scales Ki and Kd before reusing gains from a controller that works in seconds.
- `DerivativeFilterRC` and `OutputFilterRC` are filter time constants; the README does not give their units.
- The README says CMake detects the Zephyr toolchain by itself, but gives no steps for adding the module to a west workspace and names no Zephyr version or tested board.
- The README describes a unit test option, but the top-level file list shows no tests folder. Confirm that the option works before relying on it.
- No tuning guide, recommended gains, timing figures or on-robot results are given. Treat the example gains as placeholders and do your own tuning.
- License statements conflict: the README says ISC, while GitHub detects BSD-3-Clause. Read the `LICENSE` file before reusing the code.
- The repository was created 2026-01-03 and last changed 2026-08-28. It has 1 star, and the README names no release version.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
