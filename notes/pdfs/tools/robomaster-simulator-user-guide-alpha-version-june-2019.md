# RoboMaster Simulator user guide, alpha version (June 2019)

<!-- source: https://bbs.robomaster.com/article/6224 -->
<!-- section: tools/referee-sim -->
<!-- about: Setup guide for a 2019 alpha RoboMaster match simulator: server and client configuration, solo and LAN play, login and reload keys. -->

Short setup guide, dated 2019-06-26, for an alpha RoboMaster match simulator shared in a forum post; the author is not stated. It covers solo practice and LAN matches. It is old: it had only part of the 2019 finals rules, and later seasons changed the rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201906/26/150939joj6flg6z66h6uho.attach/RM%E6%A8%A1%E6%8B%9F%E5%99%A8%E4%BD%BF%E7%94%A8%E6%8C%87%E5%8D%97.pdf) · [Forum post](https://bbs.robomaster.com/article/6224) · 8 pages · 2019

## Key points

- The package has three programs: RMServer and RMServerUI on the host computer, and the RMSimulator.exe client for each player.
- Solo practice: run RMServer and RMServerUI on your own PC, then set the client's server address to that PC's IP or to 127.0.0.1.
- The server address is in ServerIP.txt, in the Config folder under RMSimulator_Data and its streaming assets folder. The guide spells that folder 'SteramingAssets', so check the real name on disk.
- Multiplayer: join all PCs through a router or switch, choose one as server, and put its IP in ServerIP.txt on every client. The guide's example server IP is 192.168.0.8.
- To enter a match, pick a robot ID and join, then press P in the scene to set the login ID for the UI. Robot information at the top left means the login worked.
- To reload, drive into the supply station after the match starts, line up its laser with the robot's ammo magazine, and press O to open the reload screen.
- The guide says to turn off the firewall and antivirus to run it, a security risk to weigh for old alpha software. It also advises against PCs with a weak or no graphics card, as performance was not yet optimized.

## Where to look

| Pages | Topic |
|---|---|
| 2 | Warnings: firewall, graphics card, incomplete rules |
| 3 | Solo practice setup |
| 4 | LAN multiplayer setup |
| 5 | Choosing a robot ID and entering |
| 6 | UI login inside the scene |
| 7-8 | Reloading at the supply station |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
