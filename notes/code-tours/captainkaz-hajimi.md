# Code tour: HAJIMI: browser IDE to build, flash and debug Zephyr firmware on RoboMaster boards

<!-- source: https://github.com/CaptainKAZ/hajimi -->
<!-- section: embedded/tools -->
<!-- about: Browser-based IDE that builds, flashes and debugs Mambo and Zephyr firmware on RoboMaster boards A and C and the dm_mc02, with tools for AI agents. -->

A static web IDE (VS Code for the web plus a WebAssembly toolchain) for Mambo and Zephyr firmware on `robomaster_board_c`, `robomaster_board_a` and `dm_mc02`. It runs in desktop Chrome or Edge. It has unit, browser and CI tests. The compiler, probe and GDB host sources were not visible for this tour.

[Repository](https://github.com/CaptainKAZ/hajimi) · license: Apache-2.0 (per README) · commit `102631e` of 2026-12-22

## How it runs

1. SDK preparation: `.github/workflows/export-board-sdk.yml` builds a Mambo sample with `west build` for each board, runs `scripts/export_board_sdk.mjs`, and publishes `sdk-<board>.tar.gz` under the release tag `web-sdk-latest`.
2. Page load: `scripts/pwa/update-client.template.js` registers `./sw-offline.js` for offline use. While the tab is visible it checks for updates every 10 minutes, and it shows an update banner when a new version is ready.
3. Configuration: `packages/core/src/pyodide-kconfig-dts.ts` hashes board, DTS, overlay, defconfig and `prj.conf` with SHA-256. A known hash reuses `zephyr.dts`, `devicetree_generated.h`, `.config` and `autoconf.h`.
4. On a new hash, the runner from `createBrowserConfigCodegenRunner` in `packages/core/src/kconfig-dts-browser.ts` runs Zephyr's `edtlib` and `kconfiglib` in Pyodide. If that fails, it merges the settings into the SDK baseline as text.
5. Source list: `parseCMakeLists` in `packages/core/src/cmake-parser.ts` reads `CMakeLists.txt` and returns sources, include folders, defines and sources enabled by `CONFIG_*` options.
6. Compile: by name and README, `packages/core/src/compiler-pipeline.ts` and `wasi-llvm-app.ts` run `llvm-arm.wasm` in the browser to make `zephyr.elf`. Their code was not visible.
7. On save: `handleDocumentSave` in `packages/vscode-ext/src/c-symbol-indexer.ts` re-indexes the C file, calls `syntaxCheckFile` if available, and shows the results as editor diagnostics.
8. Flash: `packages/vscode-ext/src/agent-bridge.ts` describes the order: pause the plotter probe, write, verify, reset, load the ELF, resume. The drivers are `webusb-stlink.ts` and `webhid-cmsis-dap.ts` in `packages/core/src` (not visible).
9. Inspect: `packages/core/src/build-analyzer.ts` parses the ELF, `zephyr.map` and `.su` files into flash, RAM and stack reports. `packages/vscode-ext/src/build-analyzer-view.ts` draws them as a treemap and tables.
10. AI agents: `packages/cli/src/cli.ts` with the `mcp` command starts a stdio MCP server and a WebSocket bridge on `127.0.0.1:17890`. `mcp-server.ts` forwards tool calls to the open IDE tab, where `agent-bridge.ts` handles them.

## Read in this order

| File | What is there |
|---|---|
| [`README.en.md`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/README.en.md) | English overview, feature list, roadmap and local build commands |
| [`docs/web-ide-tutorial.md`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/docs/web-ide-tutorial.md) | Beginner tutorial, in Chinese; `docs/web-ide.md` is the full guide, also in Chinese |
| [`packages/core/src/index.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/core/src/index.ts) | Export list of the core library; use it as an index of modules |
| [`packages/core/src/pyodide-kconfig-dts.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/core/src/pyodide-kconfig-dts.ts) | Configuration hash, cache, and the text merge used when Pyodide is absent |
| [`packages/core/src/kconfig-dts-browser.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/core/src/kconfig-dts-browser.ts) | Kconfig parser, `prj.conf` editing, Pyodide script and its fallback |
| [`packages/core/src/cmake-parser.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/core/src/cmake-parser.ts) | Small CMake reader for Zephyr and Mambo projects |
| [`packages/core/src/compiler-pipeline.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/core/src/compiler-pipeline.ts) | Browser build pipeline (not visible for this tour) |
| [`packages/core/src/webusb-stlink.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/core/src/webusb-stlink.ts) | ST-Link over WebUSB; `webhid-cmsis-dap.ts` is the CMSIS-DAP version (neither visible) |
| [`packages/core/src/build-analyzer.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/core/src/build-analyzer.ts) | ELF32 and linker map parser, board memory table, stack risk report |
| [`packages/vscode-ext/src/extension.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/vscode-ext/src/extension.ts) | VS Code extension entry point by name (not visible) |
| [`packages/vscode-ext/src/agent-bridge.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/vscode-ext/src/agent-bridge.ts) | `MAMBO_MCP_TOOLS`: definitions and handlers for the 37 agent tools, with safety levels |
| [`packages/vscode-ext/src/c-symbol-indexer.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/vscode-ext/src/c-symbol-indexer.ts) | Code navigation, completion, formatting and on-save syntax checks |
| [`packages/vscode-ext/src/gdb-mi-parser.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/vscode-ext/src/gdb-mi-parser.ts) | Parser for GDB/MI output and the hover expression finder |
| [`packages/vscode-ext/src/crash-inspector-view.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/vscode-ext/src/crash-inspector-view.ts) | Cortex-M fault register decoder, crash panel and Markdown report |
| [`packages/cli/src/mcp-server.ts`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/packages/cli/src/mcp-server.ts) | Local MCP server and WebSocket bridge; tool list is in `tool-catalog.ts` |
| [`.github/workflows/export-board-sdk.yml`](https://github.com/CaptainKAZ/hajimi/blob/102631e8b95af261caf8092ceb8ca7638dd69aa9/.github/workflows/export-board-sdk.yml) | Reusable workflow that builds the board SDK packages from a firmware repository |

## To run it on your robot

- Robot settings such as motor IDs, CAN wiring, gear ratios and gains are not in the files shown. They belong in your Mambo or Zephyr application, which this IDE opens and builds.
- New board, memory: add its flash and RAM regions to `BOARD_MEMORY_REGIONS` in `packages/core/src/build-analyzer.ts`. Example: `robomaster_board_c` has 1024 KB flash, 128 KB SRAM and 64 KB CCM.
- New board, types: extend `SupportedBoardId` (imported from `types.ts` in both `packages/core/src` and `packages/vscode-ext/src`) and `SUPPORTED_BOARDS` (from the second). The README roadmap confirms that board IDs are still hard-coded.
- New board, agent tools: add the ID to the `board` enums in both `packages/cli/src/tool-catalog.ts` and `packages/vscode-ext/src/agent-bridge.ts`. The tool list exists as two separate copies.
- New board, SDK: add a `board` and `sample` pair to the matrix in `.github/workflows/export-board-sdk.yml`. Current samples are `samples/motor/dji_m3508_demo` and `samples/motor/dm_demo`.
- Your own Mambo fork: call `export-board-sdk.yml` from it. `mambo_repo` and `mambo_ref` default to the calling repository and commit, and the SDK is released there. HAJIMI's own CI pins Mambo in `upstream-pins.json`.
- Your own hosting: `isAllowedOrigin` in `packages/cli/src/mcp-server.ts` accepts only `https://*.github.io`, `http://localhost` and `http://127.0.0.1`. Add your domain or the agent bridge returns 403.

## Worth reusing

- `parseElf32` and the memory report in `packages/core/src/build-analyzer.ts`: finds what fills flash and RAM. Needs only small helpers from `types.ts`.
- `parseMiLine` and `miGet` in `packages/vscode-ext/src/gdb-mi-parser.ts`: a GDB/MI parser with no imports in the visible code. Useful for any GDB front end.
- `decodeFaultRegisterBits` in `packages/vscode-ext/src/crash-inspector-view.ts`: decodes CFSR, HFSR, DFSR and SHCSR. Copy it out, since the file imports `vscode`; translate the bit descriptions.
- `parseCMakeLists` in `packages/core/src/cmake-parser.ts`: lists the sources and include folders of a Zephyr app without running CMake. Needs `types.ts`.
- `MamboWsBridge` in `packages/cli/src/mcp-server.ts`: links a local MCP server to a browser tab using only Node built-in modules.
- `computeSquarifiedTreemap` in `packages/vscode-ext/src/build-analyzer-view.ts`: a pure layout function. Copy it out, since the file imports `vscode`.

## Watch out

- The panels shown, their messages, the agent tool descriptions and most comments are in Chinese. The text is written directly in the source, with no translation layer in the files shown.
- If Pyodide fails, `createBrowserConfigCodegenRunner` still returns `success: true` with a warning. The scheduler caches that result and reports `usedPyodide: true`; later cache hits show no warning. Check the first run after an overlay edit.
- `computeConfigFingerprint` does not hash `kconfigSources`. A change to a workspace `Kconfig` file alone can reuse old output unless the caller adds it through `extraFingerprintParts`.
- `evaluateCmakeIfCondition` treats any `if(...)` without a `CONFIG_*` name as true. A project that branches on other CMake variables can get a different source list than a real `west build`.
- `resolveBoardMemoryRegions` falls back to the `robomaster_board_c` memory map for an unknown board name, with no warning in that function. Usage percentages would then be wrong.
- The agent bridge accepts any `https://*.github.io` page and asks for no token in the handshake. Such a page could register as a session and receive tool calls while the bridge runs.
- Flashing is Level 1; halt, reset and memory writes are Level 2. The agent itself sends `powerDisconnectedConfirmed`, and `hardware-arbiter.ts` was not visible, so check how it is used. Cut motor power before you flash or debug.
- Only 26 of 85 text files were visible, some cut short. The CLI help says `npx @hajimi/cli mcp` works only once published to npm; until then run `node packages/cli/dist/cli.js mcp`.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
