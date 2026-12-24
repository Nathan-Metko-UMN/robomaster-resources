# RM2023 Simulator LabelTool: browser dataset generator, SJTU RoboMaster Team, 2023

<!-- source: https://github.com/SJTU-RoboMaster-Team/RM2023-Simulator-LabelTool.github.io -->
<!-- section: vision/datasets -->
<!-- about: Browser simulator from SJTU that saves 2023-season armor plate and power rune screenshots with txt and JSON labels for auto-aim training. -->

A browser simulator from the Shanghai Jiao Tong University team that saves screenshots with matching label files for armor plates and the power rune. It is meant for producing auto-aim training images. The repository holds the hosted web page and a Tool folder; the README covers controls and label numbers.

[Repository](https://github.com/SJTU-RoboMaster-Team/RM2023-Simulator-LabelTool.github.io) · HTML · Jiaoloong (Shanghai Jiao Tong University) · 2023 · license: not stated · last change 2023-07-12

## What you need

- A desktop web browser with keyboard and mouse
- Python for the optional `pycontroller` batch tool (version not stated)
- Your own background images if you use `pycontroller`

## Build and run

1. Open `https://SJTU-RoboMaster-Team.github.io/RM2023-Simulator-LabelTool.github.io` in a browser.
2. In the browser settings, turn off the prompt before each download and choose a download folder, because every capture saves four files.
3. Press Tab to open the panel, then set the download file types, the dataset type and other properties.
4. Click the scene to hide the cursor. Hold the left mouse button while using WASD and the mouse to move. Esc or Space releases the cursor.
5. Press F to place a small armor plate or G to place a large one at your current position.
6. Aim the screen center at a plate to highlight it. Then hold the right mouse button to make it move with you, press number keys to change the sticker, or C to change the light bar color.
7. For the power rune, press R to start or stop rotation and T to light it in a random state.
8. Press P to capture. You get the original image, an image with boxes drawn, a txt label file and a JSON label file.

## Where things are

| Path | What is there |
|---|---|
| [`index.html`](https://github.com/SJTU-RoboMaster-Team/RM2023-Simulator-LabelTool.github.io/blob/master/index.html) | Web page that loads the simulator |
| [`Build/`](https://github.com/SJTU-RoboMaster-Team/RM2023-Simulator-LabelTool.github.io/tree/master/Build) | Build files for the web simulator |
| [`Tool/`](https://github.com/SJTU-RoboMaster-Team/RM2023-Simulator-LabelTool.github.io/tree/master/Tool) | Helper tools, including `pycontroller` for swapping backgrounds during batch generation |
| [`StreamingAssets/`](https://github.com/SJTU-RoboMaster-Team/RM2023-Simulator-LabelTool.github.io/tree/master/StreamingAssets) | Supporting assets for the simulator |
| [`TemplateData/`](https://github.com/SJTU-RoboMaster-Team/RM2023-Simulator-LabelTool.github.io/tree/master/TemplateData) | Supporting files for the web page |
| [`README.md`](https://github.com/SJTU-RoboMaster-Team/RM2023-Simulator-LabelTool.github.io/blob/master/README.md) | Controls, label numbering and changelog, in Chinese |

## Good to know

- Power rune label = color*3 + tag. Color: 0 blue, 1 red. Tag: 0 the R mark, 1 not activated, 2 activated.
- Armor label = color*13 + tag. Color: 0 blue, 1 red, 2 gray, 3 purple.
- Armor tags: 0 sentry, 1 hero, 2 engineer, 3 infantry 3, 4 balancing 3, 5 infantry 4, 6 balancing 4, 7 infantry 5, 8 balancing 5, 9 outpost, 10 and 11 base armor (README wording: large, small; confirm the order on a sample), 12 gap between armor plates.
- The txt and JSON files hold the labels in two formats, and JSON is easier to read. The README does not define the fields or the coordinate order, so inspect a sample before training.
- `pycontroller` randomly replaces the background with images you supply, as data augmentation. Its instructions are on the wiki of a separate repository, `Spphire/RM-labeling-tool`.
- Stickers and classes follow the 2023 season. Check them against current armor plates before using the images for a later season.
- The highlight on a targeted plate does not appear in saved screenshots.
- The changelog ends on 2023-07-12, which added settings for default background brightness and ambient light. The 2023-06-22 update changed the armor labeling method and added large plates.
- No license is stated. The README gives no simulator source project, build steps, offline setup, or results for models trained on these images.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
