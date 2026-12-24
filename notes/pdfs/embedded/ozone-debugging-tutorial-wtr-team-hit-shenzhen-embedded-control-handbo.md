# Ozone Debugging Tutorial, WTR team (HIT Shenzhen) embedded control handbook, 2025

<!-- source: https://github.com/thrzer/WTR-EC-DOC -->
<!-- section: embedded/tools -->
<!-- about: Short guide to installing SEGGER Ozone with J-Link or DAP-Link probes and using it to plot firmware variables live, from the WTR team at HIT Shenzhen. -->

A 12-page setup and usage guide for SEGGER Ozone, a debugger that plots firmware variables live so you do not need serial prints. It comes from the embedded control handbook written by members of team WTR at Harbin Institute of Technology, Shenzhen. The file is dated September 2025.

[Chinese PDF](https://raw.githubusercontent.com/thrzer/WTR-EC-DOC/main/%E7%94%B5%E6%8E%A7%E7%BB%8F%E9%AA%8C%E6%89%8B%E5%86%8C/doc/Ozone%E8%B0%83%E8%AF%95%E6%95%99%E7%A8%8B.pdf) · [Repo](https://github.com/thrzer/WTR-EC-DOC) · 12 pages · WTR (Harbin Institute of Technology, Shenzhen)

## Key points

- Recommended versions are Ozone 3.24 32-bit with J-Link 7.52, because this pair works with both J-Link and DAP-Link probes, including ATK wireless debuggers. If you never use DAP-Link, the latest Ozone is fine.
- Install Ozone first, then J-Link, choosing the new-instance option for both. In the J-Link installer, leave the option to update the DLL in other applications unticked, or it replaces the older driver inside Ozone.
- Afterwards, run J-Link DLL Updater from the Start menu and tick the first entry. This downgrades the driver Ozone uses, so a newer Ozone can run with the older J-Link driver.
- Project wizard: pick the Cortex-M4 core (check the FPU variant), add an SVD file to see peripheral registers, choose SWD, then load the .elf from the build folder. Ozone also accepts .bin, .hex and .axf (Keil).
- A moderate SWD speed is enough; raise it only when watching many variables with logging on. A DAP-Link probe, such as a wireless debugger, shows up as an unknown CMSIS-DAP device; select it and continue.
- For FreeRTOS, accept the plugin Ozone offers when loading the project. If no prompt appears, type Project.SetOSPlugin("FreeRTOSPlugin_CM4") in the console.
- Watched variables update only on a pause or breakpoint by default. Right-click and set a refresh rate for live values (a whole struct can be set at once), or choose Graph to plot them.
- If a graphed variable shows nothing, set Sample Freq in the data sampling window to 100 Hz or 200 Hz.
- The sampling window tracks average, minimum and maximum and can export all samples as CSV. The authors rate this as the best route for system identification and feedforward design.
- Save the Ozone project in the firmware root folder to skip setup next time. You can edit and rebuild in VS Code with Ozone open: it notices the new .elf and offers to reload and flash it.

## Where to look

| Pages | Topic |
|---|---|
| 1-4 | Installing Ozone and J-Link, and downgrading the driver |
| 4-8 | New project wizard: core, SVD file, SWD, .elf, FreeRTOS plugin |
| 9-11 | Debug windows: watch, console, terminal, code, graph, memory |
| 11 | Live variable plotting, sampling and CSV export |
| 12 | Registers, call stack, shortcuts, saving and reloading projects |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
