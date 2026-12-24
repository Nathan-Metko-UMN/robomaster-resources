# RoboMaster UI Designer: Windows referee UI drawing tool, Ultra (Chengdu University), 2025

<!-- source: https://github.com/NGC2237plus/RoboMaster_UI -->
<!-- section: embedded/referee-ui -->
<!-- about: Windows app from Ultra (Chengdu University) for drawing static operator UI graphics and exporting them as C calls for `bsp_ui.c` or a custom function format. -->

Desktop drawing app from team Ultra, Chengdu University, for laying out static operator graphics and generating C calls that match `bsp_ui.c`. It is not tied to one robot type. Basic shapes and fixed text work; numbers, ellipses and most editing tools are unfinished.

[Repository](https://github.com/NGC2237plus/RoboMaster_UI) · Ultra (Chengdu University) · 2025 · license: not stated · last change 2025-07-16

## What you need

- Windows PC (developed on Windows 11 Home 24H2; other Windows versions should work in theory)
- Display resolution set above 1920x1080
- Robot code with UI drawing functions, either `bsp_ui.c` style or your own (`bsp_ui.c` is not in the listed files)

## Build and run

1. Download the app from the repository's GitHub Releases page: https://github.com/NGC2237plus/RoboMaster_UI/releases
2. Open the app and draw lines, rectangles, circles, arcs or text. `Ctrl+Z` undoes and `Ctrl+Y` redoes.
3. If your functions differ from `bsp_ui.c`, add a named format in the settings. Replace each argument with a placeholder, e.g. `Line_Draw(${Graph}, ${id}, ${operate}, ${layer}, ${color}, ${width}, ...);`
4. Press `Ctrl+S` to generate the C code, then copy the calls into your robot's UI code.
5. Press `Ctrl+O` to import existing C drawing calls. Keep them formatted like the exported code.
6. Optional: replace the background pictures in `UltraApp\_internal\resources\images` and restart the app, so you can mark positions over your own screenshot.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/NGC2237plus/RoboMaster_UI/blob/main/README.md) | Feature checklist, shortcuts, format placeholders and known problems (Chinese) |
| [`UltraApp/`](https://github.com/NGC2237plus/RoboMaster_UI/tree/main/UltraApp) | Application folder; the README places the background images under `_internal\resources\images` here |
| [`docs/`](https://github.com/NGC2237plus/RoboMaster_UI/tree/main/docs) | Contents not described in the README |

## Good to know

- Integers and floats can only be placed as fixed strings. Values that change during a match, such as supercapacitor charge, need hand-written update code.
- The README conflicts on arcs: drawing is marked done, but arc is unchecked in the C code list, although a note there says anything drawable can be exported. Test arc export first.
- Import matches drawing calls with regular expressions. Missing spaces or line breaks, or unexpected argument types, make it fail. The author lists this as a known problem to fix later.
- Existing shapes can be modified, deleted, undone and redone. Dragging, selecting, snapping, mirroring, patterns, smart dimensions and hide/show are not implemented.
- Several export formats can be saved, with no limit on the number, and are told apart by name. This lets one install serve different UI libraries.
- The README gives no build steps or source language, and GitHub detects no main language, so plan on using the packaged app as is.
- No license is stated. Ask the author before redistributing or modifying it.
- Created February 2025, last changed July 2025. The README does not mention later referee system protocol changes, so check the exported calls against your current UI library.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
