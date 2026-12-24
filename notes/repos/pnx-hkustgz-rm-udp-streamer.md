# rm_udp_streamer: Godot viewer for RoboMaster UDP HEVC video link, PnX (HKUST Guangzhou)

<!-- source: https://github.com/PnX-HKUSTGZ/rm_udp_streamer -->
<!-- section: embedded/referee-ui -->
<!-- about: Godot 4.7 desktop viewer for the RoboMaster 1080p60 HEVC video link over UDP, with GPU decoding on Windows and Ubuntu; live recovery is unverified. -->

A Windows and Ubuntu desktop program by PnX (HKUST Guangzhou) that receives and shows the RoboMaster video link, 1080p60 HEVC over UDP. It has played a real stream on port 3334, but review stages R4 and R6 are unfinished and recovery after a live interruption is unverified.

[Repository](https://github.com/PnX-HKUSTGZ/rm_udp_streamer) · C++ · PnX (Hong Kong University of Science and Technology, Guangzhou) · license: not stated · last change 2026-11-17

## What you need

- Godot 4.7 Mono (C# build)
- Windows or Ubuntu PC
- FFmpeg, used by the C++ video core
- Windows GPU decoding: NVIDIA through CUDA/OpenGL, or D3D11VA (tested on Intel)
- Ubuntu GPU decoding: VAAPI, tested on Intel N250 and AMD Radeon 780M
- A 1080p60 HEVC video stream over UDP

## Build and run

1. Read `docs/delivery.md` for how to open the project directly, where the full release package is, and which platforms it covers.
2. Open the project (`project.godot`) in Godot 4.7 Mono. The README says the main branch already includes the tested native libraries.
3. To rebuild the native libraries with pinned dependencies, follow `docs/building.md`.
4. See `docs/usage.md` for operation and for switching the renderer, and `docs/devices.md` for device identity.

## Where things are

| Path | What is there |
|---|---|
| `docs/delivery.md` | What is delivered, how to open the project, package location, platform scope |
| `docs/usage.md` | Operation and renderer switching |
| `docs/building.md` | Build with pinned dependencies |
| `docs/support-matrix.md` | Tested range per device, performance evidence, open items |
| `docs/current-architecture.md` | Threads, latest-frame handling, buffer reuse, resource ownership |
| `docs/m1-transport.md` | UDP protocol and frame reassembly |
| `docs/m6-release.md` | Use and troubleshooting of the older D3 release |
| `docs/evidence/r6/acceptance-55fps.md` | Current 55 fps test results and their limits |
| [`native/`](https://github.com/PnX-HKUSTGZ/rm_udp_streamer/tree/master/native) | Native code, by its name; the README describes a C++/FFmpeg video core and a GDExtension display adapter |
| [`scripts/`](https://github.com/PnX-HKUSTGZ/rm_udp_streamer/tree/master/scripts) | Project scripts, by folder name; the user interface is in C# |
| [`scenes/`](https://github.com/PnX-HKUSTGZ/rm_udp_streamer/tree/master/scenes) | Godot scenes, by folder name |

## Good to know

- Local replay averages in long tests at commit `1366817`: Windows CUDA 56.17 fps, Windows Intel D3D11VA 57.21 fps, Ubuntu Intel and AMD VAAPI 59.93 and 60 fps. The target is an average of at least 55 fps, not a steady 60.
- A newer short LAN test missed the target, so the local replay results do not predict network performance. Short stutters remain on Windows.
- The current package showed a real port 3334 video link and stopped normally. After a restart there was no input, so live recovery is still unverified.
- It starts with built-in default stream parameters from a verified fixed source. New parameters in the stream take priority and are saved after a successful decode for the next start.
- The Windows NVIDIA path keeps decoded video on the GPU, with no pixel readback to the CPU. A CPU transfer path exists for compatibility.
- Acceptance of the diagnostic overhead of the current Windows package was left open, and the README says no more tests of it are planned in this round.
- No license is stated for the repository. The README says license and relinking material for the native libraries is included, so check it before reuse.
- Test scripts and video samples are kept in an outer `processing/` folder that is not in the repository's top-level listing, so repeating the team's tests may need your own samples.
- This note is based on the README and top-level file list only. The README does not give build commands, network setup or minimum hardware; the linked docs were not read.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
