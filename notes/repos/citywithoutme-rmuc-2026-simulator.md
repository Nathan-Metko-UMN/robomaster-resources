# RMUC 2026 Simulator: Unity hero plus infantry 2v2 game with LAN play (season 2026)

<!-- source: https://github.com/CityWithoutMe/rmuc-2026-simulator -->
<!-- section: autonomy/simulation -->
<!-- about: Unity simulator of RMUC 2026 for Windows: hero plus infantry 2v2 for 1 to 4 players on one LAN, with 2026 coin, ammo, outpost and power rune rules. -->

A Windows Unity simulator of the 2026 University Championship (RMUC) in which 1 to 4 people drive hero and infantry robots in 2v2 matches over a local network. It is a playable release dated 2026.10.08 with full source. The README does not name a team.

[Repository](https://github.com/CityWithoutMe/rmuc-2026-simulator) · C# · 2026 · license: not stated · last change 2026-10-08

## What you need

- Windows PC for the released client
- Same local network and same client version for all players
- Unity 6000.3.22f1 (only to build from source)
- Git LFS (before cloning)
- .NET SDK for the network tests (version not stated)
- PowerShell 7.2+ for the release packaging script
- Inno Setup 7 to build the installer

## Build and run

1. To play without Unity, open the GitHub release `v2026.10.08` and run `RMUC2026-Simulator-2026.10.8-Windows-Setup.exe`, or unzip `RMUC2026-Simulator-2026.10.8-Windows-Portable.zip` and start `RMNetwork.exe`.
2. Host: in the main menu choose the online game entry, then create a room (default port 7777). Allow the program through the Windows firewall on private networks.
3. Other players: enter the host's IPv4 address and port and join. Each player picks a free robot and marks ready, then the host starts the match.
4. To test on one PC, run `1..4 | ForEach-Object { Start-Process .\RMNetwork.exe }` in the unzipped folder. Create a room in one window and join from the others at `127.0.0.1`, port `7777`.
5. For source, install Git LFS first, then run `git clone https://github.com/CityWithoutMe/rmuc-2026-simulator.git`.
6. Open the project in Unity 6000.3.22f1 through Unity Hub and wait for the import. To play in the editor, open the `MainMenu` scene and press Play.
7. To build, use the Unity menu for online play and pick the item that builds the Windows LAN client (menu labels are in Chinese). Output: `Build/LanBuild/RMNetwork.exe`.
8. Run the transport and room tests without Unity: `dotnet run --project Tests/LanNetworking/LanNetworking.csproj`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/CityWithoutMe/rmuc-2026-simulator/blob/main/README.md) | Download, build, packaging and LAN overview, in Chinese |
| [`README/`](https://github.com/CityWithoutMe/rmuc-2026-simulator/tree/main/README) | Chinese guides, including LAN setup steps and the 2v2 rule update |
| `Assets/Script/Networking/` | Rooms, TCP transport and host-authoritative synchronization |
| `Assets/Scenes/MainMenu.unity` | Start scene and entry point for online play |
| `Assets/Scenes/SampleScene.unity` | Match field; not the entry point for online play |
| `Tests/LanNetworking/` | Transport and room tests that run without Unity, plus release scripts |
| `Tests/LanNetworking/Package-Release.ps1` | Packages a built client into a checked ZIP |
| `Tests/LanNetworking/Build-Installer.ps1` | Builds the Windows installer from the checked ZIP |

## Good to know

- Rules listed as covered: coins managed by the host, zero starting ammo, on-site and remote ammo purchase, supply zone and central highland buffs, outpost rebuild and rotation, power rune rewards, and a hero 42 mm damage block.
- Only hero and infantry are named as playable. The README does not mention sentry, engineer, drone, dart or radar station.
- LAN only: no internet matchmaking, no NAT traversal and no reconnect after a drop. Campus networks that isolate clients from each other can block joining.
- The main menu also has a local mode for driving around the field without an online room.
- Without Git LFS, large files such as the field FBX and skybox download only as pointer files.
- Do not copy the EXE alone. It needs `RMNetwork_Data`, `UnityPlayer.dll` and the other files in its folder.
- The author has not verified other Unity 6 versions. `Build/` and the Unity caches are deliberately left out of the source.
- The README describes no auto-aim, ROS or robot code interface and gives no figures for physics accuracy, so its value for algorithm testing is unknown.
- No license is stated. Ask the author before reusing code or assets.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
