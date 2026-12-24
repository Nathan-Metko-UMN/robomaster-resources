# RM Referee Aid v1.0.18: Windows setup helper for the referee system server (2022)

<!-- source: https://github.com/Inetgeek/RM-Referee-Aid -->
<!-- section: rules/referee-system -->
<!-- about: Free Windows 10/11 tool from March 2022 that sets up MySQL 8.0.28, the runtime environment and video link IPs for a local RoboMaster referee server; no source code. -->

A free Windows program by the author Colyn (InetGeek) that prepares a PC to run the RoboMaster referee server: it sets up MySQL 8.0.28, the server's runtime environment and video link IP addresses. It is a PC tool, not robot code. Only the packaged program is published, not its source.

[Repository](https://github.com/Inetgeek/RM-Referee-Aid) · 2022 · license: Freeware, no source code; README cites Creative Commons without naming a variant · last change 2022-03-28

## What you need

- PC with Windows 10 or Windows 11, 32-bit or 64-bit
- RoboMaster referee server software (RMUC, RMUL or RMUA); the README does not say it is bundled
- MySQL 8.0.28: included in the tool, cut down from about 1 GB to 50 MB
- A program that can unpack `.rar` files

## Build and run

1. Download `RM_Referee_Aid-windows_v1.0.18.rar` from the repository, or use the Releases page linked in the README.
2. Unpack the archive on the Windows PC and run the installer. The README does not name the installer file.
3. Use the program to set up the MySQL server and the referee server's runtime environment, then set the video link device IP if needed.
4. For button-by-button steps, open the repository wiki or the author's CSDN tutorial, both linked in the README. The README itself has no detailed steps.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Inetgeek/RM-Referee-Aid/blob/main/README.md) | Feature list, supported server versions, change list, and links to the wiki and tutorial (in Chinese) |
| [`RM_Referee_Aid-windows_v1.0.18.rar`](https://github.com/Inetgeek/RM-Referee-Aid/blob/main/RM_Referee_Aid-windows_v1.0.18.rar) | The packaged Windows program, the only other file in the repository |

## Good to know

- No source code or build instructions are listed, so you cannot check or change what the program does before running it.
- It changes system settings: it installs a database, controls the PC firewall and configures networking. A spare or dedicated PC is the safer choice.
- The README claims support for all RMUA, RMUC and RMUL server versions, but the build dates from 2022-03-28 and the repository has not changed since. Support for later seasons is not shown.
- It replaces the author's earlier RMServer-Aid (v1.0.0). The installer shrank from 102.25 MB to 16.6 MB.
- Listed fixes over the older tool include permission errors, incomplete uninstall, slow MySQL loading, and loss of normal internet access after the referee server starts.
- Extra functions: PC specification display, hints for network settings, file sharing over the local network, and shortcuts to official downloads.
- License terms are unclear: the README calls it freeware under Creative Commons, names no specific variant, and also says all rights are reserved. The repository has no license file.
- The README labels the version v1.0.18-RC, which suggests a release candidate. It gives no test results beyond thanking internal testers.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
