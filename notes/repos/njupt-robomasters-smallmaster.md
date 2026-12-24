# SmallMaster: campus water-gel match kit, NJUPT Potential team, 2026

<!-- source: https://github.com/njupt-robomasters/SmallMaster -->
<!-- section: team-admin/training -->
<!-- about: Kit for hosting a campus match between small cars firing water gel balls, with rules, a homemade referee system, player and referee software, trophies and graphics. -->

Materials for hosting a campus shooting match between student-built small cars that fire water gel balls: rules, a homemade referee system, trophies and graphics. Made by the Potential team at Nanjing University of Posts and Telecommunications, which has already run the event.

[Repository](https://github.com/njupt-robomasters/SmallMaster) · Python · PoTenTial (Nanjing University of Posts and Telecommunications) · 2026 · license: not stated · last change 2026-07-01 · **[Code tour](../code-tours/njupt-robomasters-smallmaster.md)**

## What you need

- Custom armor plates with hit detection and data return (PCB and 3D models to reproduce)
- Off-the-shelf WiFi video link module, refitted with a new shell
- Computers for the player client and the referee client
- Small cars that fire water gel balls, built by the entrant teams; the README lists no car design
- A venue and a budget, which the README says to secure from the school first

## Build and run

1. Get the school's support for a venue and funding.
2. Reproduce the referee system: PCBs, 3D models, and the software in `code/armor`, `code/client` and `code/referee`. Test that it runs properly.
3. Edit the match rules for your event, for example dates and awards. An editable .docx and a Markdown version are provided.
4. Run the event by following the procedure in the rules.

## Where things are

| Path | What is there |
|---|---|
| `code/armor` | Program for the armor plate: hit detection and data return |
| `code/client` | Player client software |
| `code/referee` | Referee client software |
| Match rules folder (Chinese name) | Campus match rules as .md, .pdf and .docx |
| Referee system folder (Chinese name) | Indexed as the referee system PCB and 3D model files |
| Trophy folder (Chinese name) | Trophy files; the README shows a shared design for the top three and a separate popularity award |
| Visual design folder (Chinese name) | Event graphics |
| [`README.md`](https://github.com/njupt-robomasters/SmallMaster/blob/master/README.md) | Overview, pictures, hosting steps and links to match videos |

## Good to know

- This is for a small campus contest with water gel balls. It is not a robot design for RMUL or RMUC, and its referee system is the team's own, not DJI's.
- The referee system has three parts: armor plates that detect hits and send data back, a WiFi video link module, and client software with separate player and referee programs.
- The README gives no build, flashing, wiring or network setup steps, and names no microcontroller, sensor, library or software version. GitHub lists Python as the main language. Expect to work out the rest from the code and design files.
- The video link is a commercial WiFi module in a new shell. The README does not name the model, so matching it may take some searching.
- No measured results are given, such as hit detection accuracy, wireless range, delay or number of robots supported.
- No license is stated. Ask the team before reusing or redistributing the files; the README invites contact from schools that want to host a similar event and lists a QQ number.
- The README is in Chinese, and the rules file names are too, so plan on translating the rules before use.
- The README links a highlights video and a match recording with commentary, both on Bilibili.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
