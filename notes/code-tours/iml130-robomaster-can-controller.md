# Code tour: robomaster_can_controller: Fraunhofer's C++/Python CAN driver for DJI RoboMaster chassis

<!-- source: https://github.com/iml130/robomaster_can_controller -->
<!-- section: s1-ep/projects -->
<!-- about: Linux C++ and Python library that drives DJI's stock RoboMaster chassis, LEDs, servos and PWM over CAN and reads back battery, wheel, IMU and position data. -->

Linux library that drives the stock DJI RoboMaster chassis over SocketCAN from a Jetson, Raspberry Pi or similar computer. It takes the place of DJI's intelligent controller and talks to the motion controller. Chassis, LED, servo, PWM and telemetry code is complete, with unit tests. There is no gimbal or shooter control.

[Repository](https://github.com/iml130/robomaster_can_controller) · license: MIT · commit `273d51c` of 2024-07-12

## How it runs

1. `RoboMaster::init()` in `src/robomaster.cpp` calls `Handler::init()` in `src/handler.cpp`, which opens the CAN interface (default `can0`) through `CanSocket::init()` in `src/can_socket.cpp` and starts three threads: receiver, sender and handler.
2. `RoboMaster::bootSequence()` in `src/robomaster.cpp` queues three fixed messages of type `0x0309`. They subscribe to IMU, ESC, velocity, battery, attitude and position data. The README gives the callback rate as 50 Hz.
3. `Handler::runSenderThread()` in `src/handler.cpp` sends a heartbeat (ID `0x201`, type `0xc309`) every 10 ms. Between heartbeats it sends queued commands.
4. User calls in `src/robomaster.cpp` build a `Message` and pass it to `Handler::pushMessage()`. `commandWheelRPM()`, `commandVelocity()` and the PWM calls clamp their inputs. Servo calls silently ignore an index or value that is out of range.
5. `QueueMsg` in `src/queue_msg.cpp` holds up to 10 messages behind a mutex. When it is full, the oldest message is dropped.
6. `Message::toVector()` in `src/message.cpp` adds the header (`0x55`, length, `0x04`, CRC8), type, sequence number and CRC16. `Handler::sendMessage()` in `src/handler.cpp` splits the result into CAN frames of up to 8 bytes.
7. `Handler::runReceiverThread()` in `src/handler.cpp` keeps only frames from ID `0x202` (motion controller), finds the `0x55` header, checks CRC8 and CRC16, and queues each complete message.
8. `Handler::runHandlerThread()` in `src/handler.cpp` passes messages to `processReceivedMessage()`, which accepts only type `0x0903` with payload start `0x20 0x48 0x08 0x00`.
9. `RoboMaster::decodeDataRoboMasterState()` in `src/robomaster.cpp` calls the decoders in `src/data.cpp` at fixed payload offsets, fills a `DataRoboMasterState` and runs the user callback on the handler thread.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/README.md) | Build steps, method table with value ranges, and the warning to send only one command every 10 to 20 ms |
| [`examples/cpp_example.cpp`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/examples/cpp_example.cpp) | Full C++ use: init, callback, enable, LED effects, wheel speed ramp up to 198 RPM, stop, disable |
| [`examples/python_example.py`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/examples/python_example.py) | The same demo through the Python module `robomaster_can_controller_py` |
| [`include/robomaster_can_controller/robomaster.h`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/include/robomaster_can_controller/robomaster.h) | Public class `RoboMaster` with units and ranges for each command |
| [`src/robomaster.cpp`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/src/robomaster.cpp) | Command payload bytes, clamps, boot subscription and telemetry payload offsets |
| [`include/robomaster_can_controller/definitions.h`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/include/robomaster_can_controller/definitions.h) | CAN IDs of the DJI modules and the LED mask constants |
| [`include/robomaster_can_controller/data.h`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/include/robomaster_can_controller/data.h) | Telemetry structs with units: battery, ESC, IMU, velocity, position, attitude |
| [`src/data.cpp`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/src/data.cpp) | Payload decoders and text output for the telemetry structs |
| [`src/handler.cpp`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/src/handler.cpp) | The three threads, 10 ms heartbeat, frame reassembly, CRC checks and error counting |
| [`src/message.cpp`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/src/message.cpp) | Message format: header, type, sequence, little-endian payload access, CRC |
| [`src/queue_msg.cpp`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/src/queue_msg.cpp) | Mutex-protected queue with a limit of 10 messages |
| [`src/can_socket.cpp`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/src/can_socket.cpp) | Linux SocketCAN open, bind, read, write and timeout |
| [`src/utils.cpp`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/src/utils.cpp) | CRC8 and CRC16 tables with start values `0x77` and `0x3692`, plus hex print helpers |
| [`src/pybind_robomaster.cpp`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/src/pybind_robomaster.cpp) | Python bindings: method names, default arguments and read-only telemetry fields |
| [`tests/`](https://github.com/iml130/robomaster_can_controller/tree/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/tests) | GoogleTest unit tests for decoders, messages, queue, CRC and clamping. None needs a robot |
| [`setup.py`](https://github.com/iml130/robomaster_can_controller/blob/273d51cd0bd983c7d5f1e1965b4a2388ad08be44/setup.py) | Builds the Python module with CMake and Ninja through pip |

## To run it on your robot

- Robot type: the code needs DJI's motion controller at ID `0x202` and its message protocol. It has no per-motor ESC current control, so a custom chassis without that controller needs a different driver.
- CAN interface: pass the name to `RoboMaster::init()`; the default is `can0`. No shown source file sets the bit rate or brings the interface up, so do that in Linux first.
- Operating system: `src/can_socket.cpp` uses Linux SocketCAN. For Windows or a microcontroller, replace `CanSocket` and the `std::thread` code in `src/handler.cpp`, and remove the unused `arpa/inet.h` include from `utils.h`.
- Speed limits: change the clamps in `src/robomaster.cpp`. They are +/-1000 RPM per wheel, +/-3.5 m/s for x and y, and +/-600 for rotation.
- More modules: gimbal `0x203` and hit detectors `0x211` to `0x214` are defined in `definitions.h` but commented out in `runReceiverThread()`. Enable them there and add a branch for their IDs in `processReceivedMessage()`, which handles only `0x202`.
- Telemetry set: if you change the subscription bytes in `bootSequence()`, also change the offsets 27, 51, 61, 97, 121 and 133 in `decodeDataRoboMasterState()`. Both are in `src/robomaster.cpp`.
- Python LED control: `src/pybind_robomaster.cpp` always uses `LED_MASK_ALL`. Add a mask argument there to control single sides.

## Worth reusing

- `CanSocket` (`src/can_socket.cpp`): small SocketCAN wrapper for any Linux CAN project. Depends only on Linux headers. Fix `setTimeout(double)` first.
- `Message` with `calculateCRC8()` and `calculateCRC16()` (`src/message.cpp`, `src/utils.cpp`): builds and parses DJI `0x55` messages, but parsing skips CRC checks. Off Linux, drop the unused `arpa/inet.h` include.
- Frame reassembly in `Handler::runReceiverThread()` (`src/handler.cpp`): pattern for rebuilding long messages from 8-byte CAN frames. Depends on `Message` and the CRC functions.
- `QueueMsg` (`src/queue_msg.cpp`): thread-safe queue that drops the oldest entry when full. Depends on `Message`, but the type is easy to swap.
- `setup.py` and `src/pybind_robomaster.cpp`: template for wrapping a C++ robot driver for Python. Needs pybind11, CMake and Ninja.

## Watch out

- Timeout bug: the test in `CanSocket::setTimeout(double)` is reversed, so 0.1 s becomes no timeout. On a silent bus the `Handler` destructor hangs in `join()`. If you fix it, stop `runReceiverThread()` counting timeouts as errors, or four will end it.
- No stop on exit: the destructor sends neither stop nor disable. The C++ example returns right after `commandDisable()`, so shutdown can beat the queued message. Wait briefly before exit.
- No command watchdog: the heartbeat runs in its own thread, so it continues if your control loop freezes. Add your own timeout that calls `commandStop()`.
- Errors are final: four send failures in a row stop the handler. Read errors are never reset, so four in a whole run also stop it. `init()` then refuses to run again; create a new `RoboMaster` object.
- The library sends as ID `0x201`, the intelligent controller's own ID. The README says that controller is not needed; leaving it on the bus would put two senders on one ID.
- Rotation units are unclear: `robomaster.h` says `commandVelocity()` takes z in radians per second, but the clamp is +/-600. Test with small values and the wheels off the ground.
- PWM calls always write all six channels (mask `0x3f`). In Python, any channel you leave out of `pwm_value()` or `pwm_frequenz()` is set to 0.
- Python can deadlock at exit: the bindings never release Python's global lock, while the destructor waits for a handler thread that may need it for your callback. `has_data` is also not exposed.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
