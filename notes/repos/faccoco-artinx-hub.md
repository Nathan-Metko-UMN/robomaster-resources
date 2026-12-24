# ARTINX-HUB: C++17 auto-aim vision framework, ARTINX (SUSTech), season not stated

<!-- source: https://github.com/faccoco/artinx-hub -->
<!-- section: vision/auto-aim -->
<!-- about: C++17 vision framework from ARTINX (SUSTech) that runs detection, tracking and prediction as config-defined CAF actors, with Daheng and Hikrobot camera support. -->

Integration framework of the ARTINX vision group for detection, tracking and motion prediction on an onboard computer. Deployment names cover infantry, sentry, drone, hero and engineer. It includes config templates, tests, debug web pages and auto-start scripts. No measured results are given.

[Repository](https://github.com/faccoco/artinx-hub) · JavaScript · ARTINX (Southern University of Science and Technology) · license: not stated · last change 2026-09-09

## What you need

- Robot computer: Intel NUC or NVIDIA Jetson (Orin is mentioned)
- Ubuntu 20.04 LTS on robots; Windows with Visual Studio 2019 is listed as not guaranteed to work
- Daheng USB2 or USB3 camera with Galaxy SDK, or Hikrobot camera with MVS SDK
- USB-to-TTL serial adapter to the embedded controller
- vcpkg: caf, glm, nlohmann-json, cpp-httplib, fmt, magic-enum, spdlog
- vcpkg: opencv4[contrib,ffmpeg], opengl, eigen3, ceres
- Optional: OpenVINO 2022
- Optional: CUDA, cuDNN and TensorRT (CUDA 12.2 is the example path)
- C++17 compiler; Clang with lld is optional

## Build and run

1. Clone and bootstrap vcpkg, then install the listed packages, e.g. `./vcpkg install caf`. `scripts/EnvSetup.sh` should cover most missing system packages.
2. Install the camera driver for your CPU architecture, plus OpenVINO 2022 or CUDA/cuDNN/TensorRT if needed.
3. Set the variables that apply in `/etc/profile`: `OPENVINO2022_PATH`, `DAHENG_SDK`, `HIK_SDK=/opt/MVS`, `CUDA_PATH`.
4. Configure CMake with `-DARTINX_HUB_CAMERA=USB3 -DCMAKE_TOOLCHAIN_FILE=<path to vcpkg>/scripts/buildsystems/vcpkg.cmake`. Use `USB2` for USB 2.0 cameras.
5. Build in CLion, then run `ArtinxHub` with the path of a config file as its first argument. See `config_templates/` and `deploy_config/`.
6. Allow serial access without root: `sudo gpasswd --add ${USER} dialout`.
7. For auto-start, `scripts/setup-service.bash` copies the build to `/opt/artinx-hub/`, installs `ArtinxHub.service` and writes the config name to `/opt/deploy_target.conf`.
8. Before debugging on a robot, stop the service: `sudo systemctl stop ArtinxHub.service`, then `sudo kill $(pidof ArtinxHub)`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/faccoco/artinx-hub/blob/develop/README.md) | Setup, deployment, troubleshooting and framework overview, in Chinese |
| `docs/actor_system.md` | How the C++ Actor Framework (CAF) is used |
| `docs/code_details.md` | Code explanation |
| `docs/tech_doc` | Further technical documents |
| `docs/jetson_startup.md` | Jetson fan and clock setup at boot |
| [`config_templates/`](https://github.com/faccoco/artinx-hub/tree/develop/config_templates) | Example configurations for the actors |
| [`deploy_config/`](https://github.com/faccoco/artinx-hub/tree/develop/deploy_config) | Deployment configurations for the robots |
| [`src/`](https://github.com/faccoco/artinx-hub/tree/develop/src) | Source code; headers are in include/ |
| [`data/`](https://github.com/faccoco/artinx-hub/tree/develop/data) | Camera calibration results and neural network/SVM weights |
| [`bringup_templates/`](https://github.com/faccoco/artinx-hub/tree/develop/bringup_templates) | Auto-start script and systemd service file |
| [`pages/`](https://github.com/faccoco/artinx-hub/tree/develop/pages) | Web pages for live debug display |
| [`tests/`](https://github.com/faccoco/artinx-hub/tree/develop/tests) | Unit tests |

## Good to know

- Each module is a CAF actor. A factory creates the actors named in the config file, then the main program broadcasts a start message. Pipelines are therefore changed through config files.
- Large data goes through a shared store called BlackBoard: the sender posts a value and sends only a typed key, and the receiver gets a copy of the value.
- Macros named `ACTOR_PROTOCOL_DEFINE` and `ACTOR_PROTOCOL_CHECK` tie each message to its parameter type. The check on the receiving side must be written by hand.
- Group masks let messages reach only selected actors. They were added for a sentry that must decide based on which of its front and rear cameras supplied the data.
- `ACTOR_EXCEPTION_PROBE` helps locate faults: timeouts in release builds, floating-point errors and unhandled exceptions in debug builds.
- For another robot, change the camera serial number, calibration, config file and serial packet format. The README lists mismatched packet formats as a cause of serial failure.
- Automatic deployment relies on the team's own GitLab server and runners. The README setup gives the runner passwordless root and prints a registration token, so use your own server and token.
- The README mixes OpenVINO versions: it asks for 2022 but sources a 2021 setup script. If vcpkg packages need dependencies that are too new, it suggests an older tag such as 2023.01.09.
- No license is stated, and no accuracy, frame rate or latency figures are given in the README. It does not say which season or robots used this version.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
