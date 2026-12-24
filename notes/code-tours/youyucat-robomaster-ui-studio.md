# Code tour: RoboMaster UI-Studio: browser designer and simulator for the operator UI (2027)

<!-- source: https://github.com/youyucat/RoboMaster-UI-Studio -->
<!-- section: embedded/referee-ui -->
<!-- about: Browser tool to design the RoboMaster operator UI, check 2027 `0x0301` limits, export C code and replay UI from C, ELF, `.bin` or serial data. -->

A static web app (plain JavaScript, no build step) to draw the operator UI, check it against 2027 `0x0301` limits, export C and replay UI traffic. Optional Node.js 18+ tools add a virtual serial port and an AI interface. It has Node and browser tests in CI, but the index lists the official client test as pending.

[Repository](https://github.com/youyucat/RoboMaster-UI-Studio) · 2027 · license: GPL-3.0 · commit `3349ac0` of 2026-12-02 · [README notes](../repos/youyucat-robomaster-ui-studio.md)

## How it runs

1. Start: serve the folder with `python -m http.server 8642` or open `index.html`. `js/projects.js` reads saved projects from `localStorage` key `rmjitui.projects.v2`, with a `.bak` copy as fallback.
2. Edit: figures are plain objects (`name`, `type`, `x`, `y`, `layer`, `color`) stored per frame. `js/model.js` and `js/view.js` hold state and canvas; their source was not shown. The origin is bottom left, 1920x1080, Y up.
3. Import C: `parseProject` in `js/cimport.js` tries this tool's own `rm_ui.c`, then generic C, then draw calls. `js/clogic.js` reads `switch` and ternary code and turns robot states into selectable `step` signals.
4. Import ELF: `importElf` in `js/elf.js` looks for CRC-valid `0x0301` frames, then DWARF draw calls (`js/elfdwarf.js`), then payloads without a header, then runs of 15-byte figures. It never executes the firmware.
5. Animate: `js/dynamic.js` samples signals (`sine`, `triangle`, `saw`, `square`, `step`). `apply` maps the value to position, size, angle, text or color, and `timeline` makes the playback steps.
6. Encode: `RMU.encodeFigure` in `js/protocol.js` packs each figure into 15 bytes. Packets carry 1, 2, 5 or 7 figures (`0x0101` to `0x0104`); each text goes alone in `0x0110`. `crc8` and `crc16` protect the frame.
7. Simulate: `RMU.FwSim.createSession` in `js/fwsim.js` models firmware sending: ADD at boot, CHANGE on differences, one figure redrawn every 150 ms, 34 ms blocked per packet. `RMU.Client` models what stays on screen.
8. Export C: `generate` in `js/codegen.js` validates the project and writes `rm_ui.h`, `rm_ui.c`, `rm_ui_port.h`, `CMakeLists.txt` and `README.md`. The default `mixed` mode sends static figures once and only changed dynamic ones later.
9. Serial: `SerialSession` in `js/serial.js` opens Web Serial at 115200 baud 8N1, or a WebSocket. `SerialDecoder` checks length, CRC8, command and CRC16, then mirrors add, update, remove and clear events to the canvas.
10. Local tools: `tools/vserial-bridge.js` relays bytes between the browser (port 8765), TCP (8766) and an optional COM port. `tools/ai-mcp.js` passes MCP tool calls to `js/ai-api.js` in the page through port 8770.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/README.md) | Chinese manual: features, shortcuts, import and export formats, serial setup. |
| [`js/protocol.js`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/js/protocol.js) | Start here. Limits, colors, robot IDs, CRC tables, 15-byte figure encoding, `.rmui` conversion, empty project, static or dynamic role. |
| [`js/codegen.js`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/js/codegen.js) | C code generator: project checks, `static`, `dynamic` and `mixed` modes, port header, generated notes. |
| [`js/serial.js`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/js/serial.js) | Packet decoder, Web Serial and WebSocket session, recording, and the serial panel UI. |
| [`js/fwsim.js`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/js/fwsim.js) | Timed model of firmware sending and of how the client applies ADD, CHANGE and delete. |
| [`js/dynamic.js`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/js/dynamic.js) | Signals, waveforms and their binding to figure properties. |
| [`js/cimport.js`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/js/cimport.js) | Rebuilds a project from several styles of C UI code. |
| [`js/clogic.js`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/js/clogic.js) | Finds state fields, texts and colors in C code, mainly in `referee_ui_redraw_item`. |
| [`js/elf.js`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/js/elf.js) | ELF section parser and `0x0301` search. DWARF work is in `js/elfdwarf.js` (not shown). |
| [`js/font.js`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/js/font.js) | Stroke font and text spacing measured from client screenshots. |
| [`js/projects.js`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/js/projects.js) | Multi-project storage in the browser, 60 projects at most. |
| [`js/ai-api.js`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/js/ai-api.js) | `window.RMDesign`: scripted add, update, preset, bind, batch, validate and export, with undo. |
| js/main.js, js/model.js, js/view.js, js/presets.js | App logic, project state, canvas and built-in components, judging by names and use. Source not shown. |
| [`tools/`](https://github.com/youyucat/RoboMaster-UI-Studio/tree/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/tools) | Virtual serial bridge, frame sender `vserial-send.js`, C header `vserial_tcp.h`, AI bridge and MCP server. |
| [`tests/run.js`](https://github.com/youyucat/RoboMaster-UI-Studio/blob/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/tests/run.js) | Node tests for protocol, dynamics, import and code generation. They are also good usage examples. `tests/e2e.mjs` is the browser test. |
| [`docs/`](https://github.com/youyucat/RoboMaster-UI-Studio/tree/3349ac0a918b709d3c6b06430ba6db26dd6cb2db/docs) | `AI_API.md`, `ELF_IMPORT.md`, `VIRTUAL_SERIAL.md` and `TEST_REPORT.md` cover the tool. `docs/design/` holds web design guides for AI agents and can be skipped. |

## To run it on your robot

- Robot ID: set it in the project. `RMU.emptyProject` in `js/protocol.js` defaults to 1. Blue IDs are red IDs plus 100, and the client ID is the robot ID plus `0x0100`. In exported C, check `rm_ui_robot_id` in `rm_ui.c`.
- Sending: connect the exported code to your referee system UART through `rm_ui_port.h`. `RM_UI_BACKEND` is 1 for `payload` and 2 for `native`; 0 is the default. The body of the port header was not shown.
- Sequence number: if your firmware already sends referee system frames on the same UART, use only one counter or sync them with `rm_ui_seq_set`. The generated `README.md` warns about this.
- Live values: signals in `js/dynamic.js` are design-time test waves. Your firmware must supply real values with setters such as `rm_ui_int_set`, `rm_ui_float_set` and `rm_ui_text_set`, then call `rm_ui_<frame>_update`.
- Rate: keep to 30 Hz and 3720 B/s, or 5120 B/s for sentry and radar station. Exported C has `rm_ui_<frame>_tick` for limiting, but its notes say you must still limit the rate yourself.
- Rules season: limits, robot IDs and bandwidth follow the 2027 protocol V1.0.0. For another season, edit `RMU.LIMITS`, `RMU.ROBOT_IDS` and `RMU.bytesPerSecFor` in `js/protocol.js`.
- C state import: the main parser in `js/clogic.js` expects `app.<field>` or `_Interactive_data->` names inside `referee_ui_redraw_item`. A second one reads any `switch` whose cases call `*_draw` functions. Adapt the patterns if your code differs.
- Testing on a PC: include `tools/vserial_tcp.h`, call `vserial_open("127.0.0.1", 8766)`, and replace the body of your UART send function with `vserial_send`.

## Worth reusing

- `js/protocol.js`: figure encoder and CRC functions. Needs only a `window` object; `tests/run.js` shows how to load it in Node.
- `SerialDecoder` in `js/serial.js`: stream decoder for `0x0301` frames that accepts any chunk size. Depends on `js/protocol.js`.
- `js/codegen.js`: C generator with 15-byte struct checks and change detection. Depends on `js/protocol.js`; uses `js/dynamic.js` for signals.
- `tools/vserial-bridge.js`: WebSocket, TCP and HTTP byte relay using only Node built-ins. The `--com` option also needs the `serialport` package.
- `tools/vserial_tcp.h`: one-file C socket sender for Windows and POSIX, with no other dependencies.
- `js/fwsim.js`: checks whether a UI recovers after a client restart. Depends on `js/protocol.js`.

## Watch out

- Color changes may not show in a match. `js/fwsim.js` says, from real-robot logs, that the client ignores color in a CHANGE packet. Its model takes a new color only from an ADD with the same name. `js/dynamic.js` previews color switching freely.
- Text length has three numbers: the protocol allows 30 bytes, `RMU.CLIENT_MAX_CELLS` cuts the display at 20 characters, and the comment beside it says the authors now keep to 18.
- `createSession` in `js/fwsim.js` defaults to `robotId: 3` and does not read the project's robot ID. Pass it in the options, or the simulated frames may carry the wrong sender.
- The README lists a limit of 7 figures per layer, but a test in `tests/run.js` checks that this warning is gone. The limit in the code is 7 figures per packet.
- The local bridges listen on `127.0.0.1` only, but have no login, allow any origin and do not check WebSocket origin. Another web page in your browser could send commands or bytes while they run.
- `tools/ai-bridge.js` and `tools/ai-mcp.js` both default to port 8770, so run only one. Only one page is active at a time; a newly connected page replaces the previous one.
- `sw.js` serves scripts from cache first under the fixed name `rmui-v20261130ef`. If you edit the code, change `CACHE` or clear the browser cache, or you may keep seeing old files.
- The license is GPL-3.0. The parts shown do not say what terms apply to exported C code, so ask the author before relying on it.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
