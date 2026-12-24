# Robomaster-Forum-Enhance: browser userscript for the RoboMaster forum

<!-- source: https://github.com/CreeperDisco/Robomaster-Forum-Enhance -->
<!-- section: tools/other -->
<!-- about: Browser userscript for the RoboMaster forum that checks in automatically, removes invalid comments and removes page clutter, with a menu switch for each feature. -->

A single-file browser userscript by GitHub user CreeperDisco that changes how the RoboMaster forum website behaves. It checks in automatically when you visit, removes invalid comments from posts and removes unrelated page elements. It contains no robot code, and no team or season is named.

[Repository](https://github.com/CreeperDisco/Robomaster-Forum-Enhance) · JavaScript · license: GPL-3.0 · last change 2025-05-19

## What you need

- Browser with a userscript extension, such as Tampermonkey or Violentmonkey

## Build and run

1. Install Tampermonkey or Violentmonkey in the browser.
2. Create a new userscript and paste in the contents of `script.user.js`, or open the install link: `https://cdn.jsdelivr.net/gh/CreeperDisco/Robomaster-Forum-Enhance/script.user.js`
3. Save the script, then refresh any RoboMaster forum page to activate it.
4. Use the script's menu commands on a forum page to switch automatic check-in, invalid comment removal and page cleanup on or off. Labels show a check mark or a cross, which appear to mean on and off.

## Where things are

| Path | What is there |
|---|---|
| [`script.user.js`](https://github.com/CreeperDisco/Robomaster-Forum-Enhance/blob/main/script.user.js) | The whole userscript |
| [`README.md`](https://github.com/CreeperDisco/Robomaster-Forum-Enhance/blob/main/README.md) | Features, installation and menu commands, in Chinese |
| [`LICENSE`](https://github.com/CreeperDisco/Robomaster-Forum-Enhance/blob/main/LICENSE) | GPL-3.0 license text |

## Good to know

- Automatic check-in runs when you visit any forum page. The README does not say whether you must be logged in.
- With comment removal on, the heading of the comment section shows a running count of removed comments.
- The script detects URL changes, such as moving to another post, and resets its state for the new page.
- The README does not define what counts as an invalid comment or list which page elements are removed.
- The README does not mention translation, and the script menu labels are in Chinese.
- Created 2025-05-16 and last changed 2025-05-19. The README names no tested browser versions, and later changes to the forum's pages could break it.
- Licensed under GPL-3.0. This note is based on the README and file list; the script's code was not reviewed.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
