# DankDroneDownloader: DJI firmware archive covering RoboMaster S1 and EP

<!-- source: https://github.com/cs2000/DankDroneDownloader -->
<!-- section: s1-ep/hacks -->
<!-- about: Known problems and fixes from the issue threads of cs2000/DankDroneDownloader. -->

Windows app and browser version for downloading old and new DJI firmware, including RoboMaster S1 and EP files. It only downloads: flashing needs separate third-party software. Unofficial.

[Repository](https://github.com/cs2000/DankDroneDownloader) · license: see repository · last change 2026-09-12

## Known problems and fixes

- **App start fails: "Unable to get server alive status" with Status code: Unauthorized (401).** PC clock is off. Sync Windows time with an NTP server. The owner says the server only accepts requests within about 10 seconds of real time (15 in issue 39). In issue 39 a user in Turkey still had the error with a correct clock; no solution shown there. ([issue 47](https://github.com/cs2000/DankDroneDownloader/issues/47))
- **App start fails: "Unable to get server alive status" with Status code: 526 (Invalid SSL certificate).** Not the same as the 401 clock error. The message says the certificate on the app's own web server failed validation, that the site owner must act and that it is not retryable. Seen 2026-07-31. No fix is visible in the part of the thread that was read. ([issue 45](https://github.com/cs2000/DankDroneDownloader/issues/45))
- **Double-clicking the app on Windows 10 64-bit 22H2 does nothing, even with the 803 runtime installed.** Owner's answer was to sync the PC clock with an NTP time server. Suggested, not confirmed by the reporter. ([issue 44](https://github.com/cs2000/DankDroneDownloader/issues/44))
- **Firmware downloaded, but flashing will not start with DUMLdore v3.2 (Mavic 3 Classic).** DankDroneDownloader only downloads; it has no flashing function. Some models cannot be flashed at all and their files are archive only. Owner recommends Drone-Hacks, as DUMLdore had not been updated for about 4 years. ([issue 30](https://github.com/cs2000/DankDroneDownloader/issues/30))
- **Windows Defender flags the exe as Trojan:Win32/Alevaul!rfn.** Owner says it is a generic false detection: recompiling the same version unchanged gave 0 VirusTotal hits. Releases are now signed and the warning is gone, so use a current release. ([issue 54](https://github.com/cs2000/DankDroneDownloader/issues/54))
- **App shows an error at launch on Windows 10 Pro after a Windows .NET update.** Owner suspected a recent Windows update broke the app and later reported the bug fixed: download the latest version from the GitHub releases page. ([issue 51](https://github.com/cs2000/DankDroneDownloader/issues/51))
- **App crashes when downloading large firmware files, e.g. Smart Controller 01.01.0040.** Confirmed bug in the part that holds the file temporarily while it streams. Fixed in build 7638.2078, so update the app. ([issue 18](https://github.com/cs2000/DankDroneDownloader/issues/18))
- **Is it a problem to run old RC-N1 controller firmware with the latest drone firmware? Can controller firmware be backed up?** Owner says old controller firmware with the latest drone firmware is fine and causes no issues. Asked about backing up the firmware already on the controller, the owner said it is not possible. ([issue 41](https://github.com/cs2000/DankDroneDownloader/issues/41))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
