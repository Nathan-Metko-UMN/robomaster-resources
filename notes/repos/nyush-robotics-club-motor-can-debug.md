# motor-can-debug: AI assistant skill for motor CAN diagnostics, NYUSH Robotics Club

<!-- source: https://github.com/NYUSH-Robotics-Club/motor-can-debug -->
<!-- section: tools/debugging -->
<!-- about: SKILL.md package that guides AI assistants through motor CAN debugging via ST-Link RTT on a RoboMaster C board or a USB-CAN adapter to Damiao motors. -->

A SKILL.md package that guides Codex and similar AI assistants through motor CAN checks, either via ST-Link RTT on a RoboMaster C board or via a USB-CAN adapter to Damiao motors. It holds instructions and reference notes only, with no firmware. Maintained by NYUSH Robotics Club.

[Repository](https://github.com/NYUSH-Robotics-Club/motor-can-debug) · NYUSH Robotics (New York University Shanghai) · license: not stated · last change 2026-11-17

## What you need

- Codex or another assistant that supports `SKILL.md` skill folders
- RTT route: RoboMaster C board and an ST-Link
- RTT route: C board firmware and RTT host program from `rm-cboard-control`, branch `Diagnosis`
- Direct route: computer, USB-CAN adapter and a Damiao motor
- Direct route: USB-CAN library from the Damiao SDK, `dmBots/motor-sdk`
- Motor: DM-J3507-2EC is the main tested model

## Build and run

1. Check that no skill with the same name is already installed. If one is, review its contents before updating or replacing it.
2. Install for Codex: `git clone https://github.com/NYUSH-Robotics-Club/motor-can-debug.git ~/.codex/skills/motor-can-debug`
3. On Windows the default folder is `%USERPROFILE%\.codex\skills\motor-can-debug`. With a custom `CODEX_HOME`, use its `skills/motor-can-debug` subfolder.
4. For another assistant that supports skill folders, import the whole repository as one skill.
5. Get the parts for your route separately: `rm-cboard-control` (branch `Diagnosis`) for RTT, or the Damiao SDK for USB-CAN.
6. Open a new chat and call `$motor-can-debug` with a task, for example a read-only communication check between C board CAN1 and a Damiao motor over RTT.

## Where things are

| Path | What is there |
|---|---|
| [`SKILL.md`](https://github.com/NYUSH-Robotics-Club/motor-can-debug/blob/main/SKILL.md) | Task routing, operating limits and rules for judging evidence |
| `references/cboard-rtt.md` | C board RTT route: firmware structure, integration, terminal protocol and host tools |
| `references/usb-can.md` | Direct USB-CAN route: backend choice, cross-platform setup and a read-only Python example |
| `references/troubleshooting.md` | Layered fault finding: stale cached values, communication failures and confirming a stop |
| `references/verified-setup.md` | J3507 parameters, what was actually tested, and upstream sources |
| [`agents/`](https://github.com/NYUSH-Robotics-Club/motor-can-debug/tree/main/agents) | Listed at top level; the README does not describe its contents |
| [`README.md`](https://github.com/NYUSH-Robotics-Club/motor-can-debug/blob/main/README.md) | Overview, install steps and dependency links, in Chinese |

## Good to know

- The RTT route carries two-way terminal commands, CAN send and receive events, and error counts.
- The USB-CAN route talks to Damiao motors without the Damiao assistant program. It separates two backends: the native device SDK and an HDSC CDC serial port.
- Testing was mainly on the DM-J3507-2EC. For any other motor, recheck the protocol, IDs, mode and physical parameters.
- Vendor SDKs, drivers, dynamic libraries and firmware are not included; each follows its own upstream license and platform requirements.
- Installing the skill does not flash boards, change motor parameters or drive motors. Real operations are meant to depend on the user's authorization.
- The notes also cover checking that parameter readings are fresh, low-speed motion monitoring, stop confirmation, full power supply and protocol compatibility.
- No license is stated for this repository. Ask the club before redistributing it.
- The repository was created and last changed on 2026-11-17. This note is based on the README and file list only; the reference files were not read.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
