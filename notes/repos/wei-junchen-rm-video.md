# rm_video: command-line recorder for RoboMaster live streams (RTMP and HLS), 2026

<!-- source: https://github.com/Wei-Junchen/rm_video -->
<!-- section: tools/other -->
<!-- about: Node.js command-line tool that records RoboMaster live broadcasts over RTMP or HLS, choosing streams by region and recording only while rounds are in progress. -->

A Node.js command-line tool that records RoboMaster match broadcasts. It reads the official live-stream JSON, selects streams by competition region, and starts recording when a round's status is `STARTED`. It is PC software, not robot code. Published by GitHub user Wei-Junchen; no team is named.

[Repository](https://github.com/Wei-Junchen/rm_video) · JavaScript · 2026 · license: not stated · last change 2026-03-28

## What you need

- Node.js 18 or newer
- ffmpeg
- ffprobe (recommended, normally shipped with ffmpeg)
- Network access to the official RoboMaster live-stream data, or a direct RTMP address

## Build and run

1. Check the tools: `node -v`, `ffmpeg -version`, `ffprobe -version`.
2. List the available regions and streams: `node recorder.js --list-streams`.
3. Record one region by its ID: `node recorder.js --zone-id 585`. `--zone-name` also works, but the README example uses a Chinese region name.
4. Record several streams at once from a terminal menu: `node recorder.js --interactive`. Arrows move, Space selects, `t` sets the data refresh period, `w` sets the wait between rounds, Enter starts.
5. In the recording panel, press `p` to pause or resume the current stream and `b` to go back to stream selection.
6. Record a known RTMP address directly: `node recorder.js --url "rtmp://your-live-url"`.
7. Set the output: `--output-dir "./videos"`, `--filename "rm-live.flv"`, `--format` with `flv`, `mp4`, `mkv` or `ts`, and `--segment-minutes` for fixed-length pieces. Defaults are `./recordings` and `flv`.
8. For troubleshooting, add `--verbose` for full ffmpeg logs. Tune reconnection with `--retry-delay`, `--max-retries` (accepts `infinite`) or `--no-retry`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Wei-Junchen/rm_video/blob/main/README.md) | Usage guide in Chinese: commands, all options, recording behavior |
| [`recorder.js`](https://github.com/Wei-Junchen/rm_video/blob/main/recorder.js) | Main program; every documented command runs this file |
| [`concat_recordings.js`](https://github.com/Wei-Junchen/rm_video/blob/main/concat_recordings.js) | Not described in the README; the name suggests it joins recorded files |
| [`core/`](https://github.com/Wei-Junchen/rm_video/tree/main/core) | Source folder; contents not described |
| [`lib/`](https://github.com/Wei-Junchen/rm_video/tree/main/lib) | Source folder; contents not described |
| [`package.json`](https://github.com/Wei-Junchen/rm_video/blob/main/package.json) | Node.js package file; check it for dependencies |

## Good to know

- Streams are copied with `ffmpeg -c copy`, without re-encoding, so CPU load is low. The README recommends FLV for RTMP because it is more stable.
- When a stream's `auth_key` or `src` changes, the tool reconnects to the new address automatically. Parallel recordings run as separate processes.
- Match timing comes from `current_and_next_matches.json` and stream links from `live_game_info.json`. If these official files move or change format, `--round-info-url` and `--live-info-url` can set other addresses.
- For HLS (`.m3u8`) it reports current, average and maximum packet loss and polling delay, based on segment sequence numbers. The README's figures are sample output, not a benchmark.
- Schedule dates are checked against server time first, so a wrong PC clock should not cause errors.
- The interactive mode has no quality choice, because 540p, 720p and 1080p often point to the same stream. The command line still has `--quality`.
- The README does not mention an `npm install` step or list package dependencies. Check `package.json` before the first run.
- No license is stated. The README asks users to follow platform terms, copyright and competition rules, and disclaims responsibility for content compliance.
- The repository was created 2026-03-27 and last changed 2026-03-28, so there is no sign of later maintenance. Test it against a current broadcast before relying on it.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
