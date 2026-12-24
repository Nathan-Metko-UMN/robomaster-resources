# Simba Connect: remote desktop for robot computers (Simba Robotics, Heilongjiang Univ.)

<!-- source: https://github.com/simba-robotics/sr-con -->
<!-- section: tools/debugging -->
<!-- about: Rust client and robot gateway for opening a Linux robot computer's desktop over LAN or USB, with video forwarding and boot service control; source only. -->

A Rust desktop client and robot-side gateway by Simba Robotics that find a robot's onboard computer over a LAN or USB cable, verify its identity and show its desktop. It also forwards video and manages boot services. It is not tied to one robot type. Source and packaging scripts are provided, but no prebuilt packages.

[Repository](https://github.com/simba-robotics/sr-con) · Rust · Simba Robotics (Heilongjiang University) · license: GPL-2.0-only · last change 2026-12-11

## What you need

- Robot: onboard computer running a Linux distribution with systemd
- Robot: a local RDP desktop backend; `simba-setup` installs Xfce and xrdp on a fresh Ubuntu 24.04 system
- Operator PC: Linux (native package or Flatpak); Windows and macOS packages can be built but are untested
- Connection: shared LAN, or a direct USB cable that meets the conditions in `packaging/USB.md`
- Build: Rust with Cargo; the client uses the Iced GUI library and a FreeRDP adapter

## Build and run

1. Build the packages from source. Read the local build section of `CONTRIBUTING.md` and `packaging/RELEASE.md`; packaging scripts such as `scripts/package-deb.py` and `scripts/package-flatpak.sh` are in `scripts/`.
2. Install the server on the robot by following `packaging/INSTALL.md`, which also lists the firewall ports.
3. On a fresh Ubuntu 24.04 robot, run `simba-setup` to install Xfce and xrdp. A robot that already has a desktop keeps it; see `crates/session/README.md` for backend setup.
4. Install the client on your PC and open Simba Connect.
5. Pick the robot in the device list. On the first LAN connection, compare the SHA-256 fingerprint in the window with the one on the robot, then click `Trust and connect`.
6. At the login screen, enter the robot's Linux username and password.

## Where things are

| Path | What is there |
|---|---|
| [`packaging/INSTALL.md`](https://github.com/simba-robotics/sr-con/blob/main/packaging/INSTALL.md) | Server and client installation, first connection, firewall ports, boot services |
| [`packaging/USB.md`](https://github.com/simba-robotics/sr-con/blob/main/packaging/USB.md) | USB direct connection: wiring layouts and configuration |
| [`docs/usage.md`](https://github.com/simba-robotics/sr-con/blob/main/docs/usage.md) | Viewer use: reconnecting, copying text, sending files, video, switching displays |
| [`docs/troubleshooting.md`](https://github.com/simba-robotics/sr-con/blob/main/docs/troubleshooting.md) | Fixes for a missing robot, no login screen or no video picture |
| [`docs/verification.md`](https://github.com/simba-robotics/sr-con/blob/main/docs/verification.md) | Which combinations were tested and which were not |
| [`docs/media.md`](https://github.com/simba-robotics/sr-con/blob/main/docs/media.md) | Capture, encoding and transport of camera and RViz images |
| [`CONTRIBUTING.md`](https://github.com/simba-robotics/sr-con/blob/main/CONTRIBUTING.md) | Software architecture, protocol, local build and integration tests |
| [`crates/client/`](https://github.com/simba-robotics/sr-con/tree/main/crates/client) | Iced client: discovery, connection and viewer interface |
| [`crates/server/`](https://github.com/simba-robotics/sr-con/tree/main/crates/server) | Gateway process that runs on the robot |
| [`crates/transport/`](https://github.com/simba-robotics/sr-con/tree/main/crates/transport) | QUIC transport, device identity, authorization and protocol frames |
| [`crates/session/`](https://github.com/simba-robotics/sr-con/tree/main/crates/session) | Desktop backend setup and display output control, including virtual outputs |
| [`crates/link/`](https://github.com/simba-robotics/sr-con/tree/main/crates/link) | USB topology, LAN discovery and the `simba` diagnostic tool |

## Good to know

- The robot gateway accepts authorized connections over QUIC and passes the desktop stream to an RDP backend on the same machine, so a working RDP desktop on the robot is required.
- Native installation and connection on Windows and macOS have not been verified. Check `docs/verification.md` for tested combinations before relying on it.
- There is no prebuilt release repository, so you must build the packages yourself. The README does not give build commands; it points to `CONTRIBUTING.md`.
- The README gives no latency, frame rate or bandwidth figures. `benchmarks/` holds a test method for real robots and `latency.py` for taking your own measurements.
- Boot services on the robot can be viewed and changed remotely; `packaging/INSTALL.md` covers this. `tools/server-settings/` holds a Tk settings tool for the robot.
- The display tools can fix the resolution, switch outputs and provide a virtual output. See `crates/session/DISPLAY.md`.
- The README is in Chinese.
- The license is GPL-2.0-only. The full text is in `LICENSE`.
- The project is new: the repository was created on 2026-12-01 and last changed on 2026-12-11.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
