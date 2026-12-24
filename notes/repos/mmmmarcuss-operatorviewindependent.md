# OperatorViewIndependent: shared Hikrobot camera capture with browser first-person view

<!-- source: https://github.com/Mmmmarcuss/OperatorViewIndependent -->
<!-- section: vision/camera-calibration -->
<!-- about: Linux C++17 and Python tool that shares one Hikrobot USB camera between auto-aim and a browser first-person view, so video survives an auto-aim exit. -->

Linux software in which one process owns the Hikrobot USB camera and shares full BGR frames with auto-aim and a web viewer, so video continues if auto-aim exits. Written around an existing "Hero" auto-aim project. Tested on one real camera; team not stated.

[Repository](https://github.com/Mmmmarcuss/OperatorViewIndependent) · Python · license: not stated · last change 2026-10-31

## What you need

- Linux
- C++17 compiler and CMake
- Python 3 with NumPy and OpenCV
- Hikrobot MVS SDK for real capture, default paths `/opt/MVS/include` and `/opt/MVS/lib/64`; not included in the repository
- Hikrobot USB camera; tested model is MV-CS016-10UC at 1440x1080
- Python GTK 3 (PyGObject) for the desktop control window
- Node.js for the browser client test
- systemd user services for the documented deployment

## Build and run

1. Build without a camera: `cmake -S . -B build-offline -DHERO_WITH_MVS=OFF -DCMAKE_BUILD_TYPE=RelWithDebInfo`, then `cmake --build build-offline -j2`.
2. Test with synthetic images: `ctest --test-dir build-offline --output-on-failure`. The README also lists Python unit tests, a Node test and `tests/integration.py`.
3. For the real camera, install the MVS SDK and run `python3 tools/stage_release.py --base "$HOME/OperatorViewIndependent"`. It fills `build/` and `releases/` but starts no service. Keep that folder name.
4. Read `CUTOVER.md`, then stop any program that opens the camera directly, including the old auto-aim.
5. In the generated release, copy `etc/camera.env.example` to `etc/camera.env` and set the camera serial number, exposure and gain.
6. Check the generated services in `review-units/`, then install them to `~/.config/systemd/user/`.
7. Run `systemctl --user daemon-reload`, then `systemctl --user start hero-camera.service` and `systemctl --user start hero-operator-view.service`.
8. Open `http://<robot IP>:8081/` in a browser. Check `/health` for frame age and encode rate; it returns 503 when there is no fresh frame.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Mmmmarcuss/OperatorViewIndependent/blob/main/README.md) | Build, deployment, auto-aim interface, timestamps and HTTP endpoints |
| [`CUTOVER.md`](https://github.com/Mmmmarcuss/OperatorViewIndependent/blob/main/CUTOVER.md) | How to move camera ownership to the capture process, and how to roll back |
| [`CURRENT_DEPLOYMENT.md`](https://github.com/Mmmmarcuss/OperatorViewIndependent/blob/main/CURRENT_DEPLOYMENT.md) | Snapshot of the authors' own on-site deployment |
| [`CMakeLists.txt`](https://github.com/Mmmmarcuss/OperatorViewIndependent/blob/main/CMakeLists.txt) | C++ build; `HERO_WITH_MVS` switches the camera SDK on or off |
| [`include/`](https://github.com/Mmmmarcuss/OperatorViewIndependent/tree/main/include) | Headers for programs that read the shared frames |
| `adapter/shared_frame_wrapper.hpp` | Example adapter for the existing Hero auto-aim project |
| `tools/stage_release.py` | Builds a release and generates services for review |
| [`tests/`](https://github.com/Mmmmarcuss/OperatorViewIndependent/tree/main/tests) | Offline tests, plus `real_acceptance.py` for a supervised test on the real robot |
| [`src/`](https://github.com/Mmmmarcuss/OperatorViewIndependent/tree/main/src) | Source folder; contents not described in the README |
| [`web/`](https://github.com/Mmmmarcuss/OperatorViewIndependent/tree/main/web) | Web folder; contents not described in the README |
| [`desktop/`](https://github.com/Mmmmarcuss/OperatorViewIndependent/tree/main/desktop) | Desktop folder; the README describes a control window for video on/off, address and autostart |
| [`deploy/`](https://github.com/Mmmmarcuss/OperatorViewIndependent/tree/main/deploy) | Deployment folder; contents not described in the README |

## Good to know

- To connect auto-aim, link `libhero_frame.so`, include `hero_opencv_reader.hpp` and call `next(frame)` on a `hero::OpenCvReader`. When it returns true, `frame.bgr` holds the uncompressed full-resolution image and `frame.receipt_time()` its host receipt time.
- Web video defaults to at most 800x600, JPEG quality 65 and a 20 FPS target. The page requests one latest image at a time, so a slow link does not build up old frames.
- Shared memory is `/dev/shm/hero_camera_v3_<uid>` and holds only the newest frame. Run readers as the same user or set a matching path. Do not delete it or the writer lock during capture.
- By default auto-aim rejects frames older than 250 ms and the web viewer rejects frames older than 500 ms.
- `capture_monotonic_ns` is the time the host received the image in the MVS callback, not the exposure time. The README says the hardware tick unit and the mapping from exposure to host clock still need to be verified.
- The web page has no login or TLS, so keep it on the local network. Its frame age is an estimate, not a calibrated exposure-to-screen delay. Its exposure setting changes only the browser display.
- The authors report tests on an MV-CS016-10UC: 1440x1080 frames, separate web scaling, and starting and stopping readers independently. The test reports are not in the repository, and the README gives no latency figure.
- For another robot, write your own auto-aim adapter: `tools/prepare_aim_candidate.py` only fits the authors' project. The `tools/remote_readonly` scripts also need your own address, user name and folders.
- No license is stated. The repository was created and last changed on 2026-10-31. This note is based on the README and file list only; the code was not read or run.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
