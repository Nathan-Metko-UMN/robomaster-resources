# RoboMaster UI-Studio: browser designer and simulator for the operator UI (2027 protocol)

<!-- source: https://github.com/youyucat/RoboMaster-UI-Studio -->
<!-- section: embedded/referee-ui -->
<!-- about: Browser tool to draw the RoboMaster operator UI, check it against 2027 0x0301 limits, export C code, and replay UI from C, ELF, .bin or serial; official client test pending. -->

Browser tool to draw the RoboMaster operator client UI, check it against referee system 0x0301 limits, and export C code. It also replays UI from C projects, ELF firmware, .bin captures or serial. Community project crediting the CR team of Jinling Institute of Technology; code generator is labelled v0.0.1.

[Repository](https://github.com/youyucat/RoboMaster-UI-Studio) · JavaScript · 2027 · license: GPL-3.0 · last change 2026-12-03 · **[Code tour](../code-tours/youyucat-robomaster-ui-studio.md)**

## What you need

- Web browser; no build step, can be installed as a PWA and used offline
- Python, only for the README's example local web server
- Node.js 18+ for the virtual serial bridge
- Browser with Web Serial for a real port, 115200 baud 8N1
- C11 compiler for the exported code (README checks it with GCC)
- Firmware built with `-g` for the best ELF import results
- Optional: com0com for a virtual COM port pair
- Optional: an MCP client for AI agent control

## Build and run

1. Open https://youyucat.github.io/RoboMaster-UI-Studio/, or double-click `index.html` in a local copy.
2. To serve it locally, run `python -m http.server 8642` in the repository and open `http://127.0.0.1:8642/`.
3. In the project menu, load the basic infantry HUD template (26 shapes), then edit shapes, layers and colors. Watch the protocol and bandwidth checks at the bottom.
4. Export C code in mixed mode (recommended): static shapes are sent once, dynamic ones only when changed. Other exports: `.bin`, PNG, SVG, `.rmui`, JSON.
5. In `rm_ui_port.h`, set `RM_UI_BACKEND` to raw, payload or native and implement the matching send hook, for example `RM_UI_WRITE(buf, len)` for raw.
6. In firmware, call `rm_ui_<frame>_init()`, feed live values with `rm_ui_<frame>_signal_<id>(value)`, then call `rm_ui_<frame>_tick(now_ms)` regularly.
7. To test without hardware, use the quick test in the serial panel (current frame, `.bin`, ELF or hex). For the virtual port, run `node tools/vserial-bridge.js` and connect.
8. To run the tests: `npm install`, `npm test`, `npm run test:e2e`.

## Where things are

| Path | What is there |
|---|---|
| [`index.html`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/main/index.html) | App entry point, opens without a build |
| `js/protocol.js` | Bit packing, CRC, 0x0301 frame generation, .rmui format |
| `js/codegen.js` | C code generator |
| `js/presets.js` | 44 preset UI components |
| `js/cimport.js` | Import of UI from C source |
| `js/elf.js` | ELF parsing and UI extraction; DWARF call recovery is in js/elfdwarf.js |
| `js/serial.js` | Real and virtual serial, recording, timeline |
| `tools/vserial-bridge.js` | Virtual serial bridge: WebSocket, TCP, COM, HTTP |
| `tools/ai-mcp.js` | MCP server and local HTTP bridge for AI agents |
| `docs/TEST_REPORT.md` | Test report |
| `docs/ELF_IMPORT.md` | ELF import details; see also docs/VIRTUAL_SERIAL.md and docs/AI_API.md |
| [`tests/`](https://github.com/youyucat/RoboMaster-UI-Studio/tree/main/tests) | Node regression tests and Playwright browser test |

## Good to know

- Not yet verified: long runs over real Web Serial hardware, and add/update/remove on the official client. Test on your own referee system before a match.
- The README reports 36/36 Node tests passing, a Playwright Chromium test, and GCC builds with `-Wall -Wextra -Werror` for all 3 modes x 3 backends.
- Limits listed for 2027: 7 shapes per packet, 127 B per packet, 30 Hz, and 3720 B per 1000 ms (5120 B for sentry and radar station). Shape names are 3 bytes and must be unique in a frame. It covers the serial UI only, not the 2027 custom client.
- Signals in the designer are only a playback preview. On the robot, your firmware must pass real values to the generated signal functions.
- Dynamic text needs a fixed width, or old characters stay on screen. The README also says a CHANGE command does not reliably recolor a shape: delete the layer and redraw it to change color.
- C import is static parsing: no macros, function pointers or runtime logic. ELF import does not run the firmware; stripped or optimized builds may need a serial capture instead.
- 0x0301 has no rotation field. Rotated rectangles are exported as 4 lines and rotated ellipses as line segments; text and numbers only move their anchor and stay upright.
- It reads and writes the `.rmui` format of the Nanjing University of Aeronautics and Astronautics (NUAA) designer, but 3-byte naming differs. Do not mix object keys from the two tools on one robot.
- GPL-3.0 license. Projects are stored in browser localStorage (60 at most), so export important ones as JSON. The shared component library is still empty.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
