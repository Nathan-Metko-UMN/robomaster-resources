# hik-mvs: Hikrobot MVS camera client as a Linux AppImage, plus SDK mirror (Alliance, NJUST)

<!-- source: https://github.com/Alliance-Algorithm/hik-mvs -->
<!-- section: vision/camera-calibration -->
<!-- about: Hikrobot MVS camera client packed as a Linux AppImage for USB3 cameras, with an unofficial SDK mirror for x86_64 and aarch64. -->

Unofficial mirror of Hikrobot's MVS camera SDK for x86_64 and aarch64 Linux, with a script that repacks the MVS desktop client as a single-file AppImage. Published by Alliance (Nanjing University of Science and Technology). It is a camera setup tool, not robot code, and supports USB3 Vision cameras only.

[Repository](https://github.com/Alliance-Algorithm/hik-mvs) · Shell · Alliance (Nanjing University of Science and Technology) · license: not stated · last change 2026-04-26

## What you need

- Hikrobot USB3 Vision industrial camera
- Linux desktop, x86_64 or aarch64
- System `libusb-1.0.so.0` (package `libusb-1.0-0`)
- X11, OpenGL and libudev from the host system
- Packages `libgl1` and `libxcb-icccm4` if missing

## Build and run

1. Download `mvs-app-{tag}-x86_64.AppImage` or `mvs-app-{tag}-aarch64.AppImage` from the repository's GitHub Releases.
2. If host libraries are missing, run `apt install libusb-1.0-0 libgl1 libxcb-icccm4`.
3. Mark the AppImage as executable and run it. This is the usual AppImage procedure; the README does not spell it out.
4. For CI or your own camera code, download `mvs-sdk-x86_64.tar.gz` or `mvs-sdk-aarch64.tar.gz` from the same release.
5. To build the AppImage yourself, run `./package-appimage.sh`, which fetches the SDK from the latest release. Add `--arch arm64` for aarch64.
6. To build from a local SDK archive, run `./package-appimage.sh --arch amd64 --source ./mvs-sdk-x86_64.tar.gz`.
7. To check a build, unpack it with `--appimage-extract` and run `ldd` on `squashfs-root/mvs-gui/bin/MVS` with the `LD_LIBRARY_PATH` given in the README. No line should say `not found`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Alliance-Algorithm/hik-mvs/blob/main/README.md) | Purpose, release files, limits, update procedure, packaging and verification commands (Chinese) |
| [`package-appimage.sh`](https://github.com/Alliance-Algorithm/hik-mvs/blob/main/package-appimage.sh) | Script that downloads or reads the SDK archive and builds the AppImage |
| `docs/what-did-mvs-installation-do.md` | List of the system changes made by Hikrobot's official `setup.sh` |
| [`.github/`](https://github.com/Alliance-Algorithm/hik-mvs/tree/main/.github) | GitHub Actions workflow that builds both AppImages when a release is published |

## Good to know

- Only USB3 Vision is kept. GigE Vision, CameraLink, CXP, XoF and MVFG frame grabber drivers, the virtual camera and the grabber configuration tool are removed. Other camera types are untested.
- The mirror exists because Hikrobot's download page blocks non-browser downloads, which breaks CI pipelines and automated setup.
- The official `setup.sh` writes udev rules, edits `/etc/profile` and users' shell files, adds four boot services, builds kernel modules and changes network settings. The AppImage does none of this; deleting the file uninstalls it.
- Because no udev rules are written, a normal user may lack permission to open the USB camera. The README does not cover this, so you may need to add your own rule.
- The vendor's old bundled libusb is removed, so the host must supply it. Writable folders such as Temp and Cfg are linked to `/tmp/mvs-runtime/`, so saved client settings may not survive a reboot.
- To update, download `MVS_Linux_STD_V{version}_{date}.zip` in a browser, extract the `MVS.tar.gz` for each architecture, rename them and upload both to a new release. GitHub Actions then builds and attaches the AppImages.
- Both AppImages are built on an x86_64 machine with `appimagetool`; the aarch64 one needs no QEMU.
- The README uses `MVS-5.0.0_x86_64_20260421` as an example folder name but does not state which SDK version the release contains.
- No license is stated, and the SDK is Hikrobot's own software. The repository was created and last changed on 2026-04-26, so check Hikrobot's site for newer versions.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
