# RMSpectatorMode: web page for watching several RoboMaster live views at once (2026)

<!-- source: https://github.com/ZhichuCen/RMSpectatorMode -->
<!-- section: tools/other -->
<!-- about: Static web page that plays the RoboMaster main broadcast and robot first-person live streams side by side, with 1, 2 or 4 large views or a 4x4 grid. -->

Static web page that reads DJI's live match JSON and plays the main regional broadcast and robot first-person streams side by side. It is a viewing tool, not robot code, and needs no backend or build step. Published by GitHub user ZhichuCen; no team is stated.

[Repository](https://github.com/ZhichuCen/RMSpectatorMode) · JavaScript · 2026 · license: not stated · last change 2026-05-20

## What you need

- Web browser; HLS video plays through `hls.js`, while Safari uses its native HLS first
- Network access to the DJI CDN (`rm-static.djicdn.com`)
- Python 3 for the README's local preview server, or another static file server
- GitHub Pages for the documented hosting method; no backend needed

## Build and run

1. Local preview: in the repository folder run `python3 -m http.server 8080`, then open `http://localhost:8080`.
2. Opening `index.html` directly can also work, but browser rules for local files may differ, so the README advises using a local server.
3. To host it, push `index.html`, `styles.css`, `app.js` and `README.md` to a GitHub repository.
4. In the repository settings open `Pages`, choose the current branch and the root folder as source, save, then open the URL that GitHub gives.
5. In the page, pick the regional zone, the layout and the views. Press refresh if a stream fails or its status changes.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ZhichuCen/RMSpectatorMode/blob/master/README.md) | Feature list, local preview, GitHub Pages deployment and stream troubleshooting, in Chinese |
| [`index.html`](https://github.com/ZhichuCen/RMSpectatorMode/blob/master/index.html) | Page entry point |
| [`app.js`](https://github.com/ZhichuCen/RMSpectatorMode/blob/master/app.js) | The only JavaScript file listed, so the place to look for JSON reading, stream and layout logic |
| [`styles.css`](https://github.com/ZhichuCen/RMSpectatorMode/blob/master/styles.css) | Page styling |

## Good to know

- Data comes from `https://rm-static.djicdn.com/live_json/live_game_info.json`. The page reads `zoneLiveString` for the main view and `fpvData[].sources` for robot views, so a change to DJI's format could break it.
- Layouts: 1 large view with small ones at the right, 2 large side by side or 4 large in a grid with small ones below, or a 4x4 grid of small views. With 2 or 4 large views, each large slot can be given its own stream.
- Large views prefer the highest quality, 1080p, but the 4-large layout defaults to 720p. Large-view quality can be switched by hand. Small previews prefer 540p to save bandwidth.
- Small views have three modes: live preview, data saver that loads low-quality streams only for visible tiles, and avatar only.
- Other controls: red-first or blue-first ordering, view filter, picture-in-picture, fullscreen for one stream, global mute, and a clean mode that hides everything except the video and an exit button.
- Stream links carry an `auth_key` that can expire. The JSON is read on first load; pressing refresh fetches current links.
- Streams fail if the zone or view is not live, the key has expired, or the network cannot reach the DJI CDN. The README mentions no recording or replay.
- On GitHub Pages the page disables the Referer header because the DJI CDN blocks requests by source.
- No license is stated. The README does not give the `hls.js` version or a list of tested browsers. Last change was 2026-05-20.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
