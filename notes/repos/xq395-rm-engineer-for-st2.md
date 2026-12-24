# RM Engineer: unofficial Slay the Spire 2 mod themed on a RoboMaster team

<!-- source: https://github.com/xq395/RM_Engineer_for_ST2 -->
<!-- section: team-admin/culture -->
<!-- about: Unofficial Slay the Spire 2 mod that turns RoboMaster team life into a 92-card demo character; mainly Chinese in-game text, no real robot code. -->

Fan-made game mod that adds a playable RoboMaster engineer to Slay the Spire 2. The player summons robots as allies and upgrades them with team member cards. It is an early public demo with 92 cards, and contains no code or design for a real robot.

[Repository](https://github.com/xq395/RM_Engineer_for_ST2) · C# · license: MIT · last change 2026-07-21

## What you need

- Slay the Spire 2 (compatible game version not stated)
- BaseLib mod, in a version that matches your game version (number not stated)

## Build and run

1. Install and enable a BaseLib version compatible with your current game version. The README gives no further install or build steps.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/xq395/RM_Engineer_for_ST2/blob/main/README.md) | Full description in Chinese and English: mechanics, special terms, demo content and limitations |
| [`LaughmanCode/`](https://github.com/xq395/RM_Engineer_for_ST2/tree/main/LaughmanCode) | Mod source code, judging by the name; the main language is C# |
| [`Laughman/`](https://github.com/xq395/RM_Engineer_for_ST2/tree/main/Laughman) | Mod folder; contents not described, probably game assets |
| [`Laughman.csproj`](https://github.com/xq395/RM_Engineer_for_ST2/blob/main/Laughman.csproj) | C# project file |
| [`Laughman.json`](https://github.com/xq395/RM_Engineer_for_ST2/blob/main/Laughman.json) | JSON file named after the mod, probably its manifest |
| [`project.godot`](https://github.com/xq395/RM_Engineer_for_ST2/blob/main/project.godot) | Godot project file |
| [`Directory.Build.props.example`](https://github.com/xq395/RM_Engineer_for_ST2/blob/main/Directory.Build.props.example) | Example of local build settings |
| [`CARD_ART_CATALOG.md`](https://github.com/xq395/RM_Engineer_for_ST2/blob/main/CARD_ART_CATALOG.md) | Catalog of card art |
| [`INFINITE_COMBO_AUDIT.md`](https://github.com/xq395/RM_Engineer_for_ST2/blob/main/INFINITE_COMBO_AUDIT.md) | Audit of infinite card combos, judging by the name |
| [`TRIPLE_CROWN_BOSS_DRAFT.md`](https://github.com/xq395/RM_Engineer_for_ST2/blob/main/TRIPLE_CROWN_BOSS_DRAFT.md) | Draft for a boss, judging by the name |

## Good to know

- This is entertainment only. It has no use for building, programming or operating a competition robot.
- The demo lists 8 robot unit types, 10 relics, 2 custom events, 92 card illustrations and 3 potion icons.
- Robots have their own HP, block and intents and act each turn. Guard units absorb attack damage left after the player's block; some robots cost gold each turn to act.
- Team members represent the mechanical, embedded control, vision and hardware groups. Cards can also lend out a robot or member for a short-term gain, which mimics shared field time and equipment.
- In-game text is mainly Chinese and other languages are unfinished, so a player who cannot read Chinese will have trouble with the cards. The README has a full English section.
- The README warns of bugs, blocked progress, save compatibility problems and conflicts with other mods. Later versions may not load old saves.
- Balance is not widely tested, and some decks can become far stronger than the base-game characters. Some art is still placeholder and there is no custom animation.
- Build steps, a download location and the supported game version are not given in the README.
- MIT license. Not affiliated with RoboMaster or the Slay the Spire 2 developers. The repository was created 2026-07-11 and last changed 2026-07-21.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
