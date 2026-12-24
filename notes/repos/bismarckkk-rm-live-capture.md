# RM Live Capture: recorder for official RoboMaster match livestreams

<!-- source: https://github.com/bismarckkk/RM-Live-Capture -->
<!-- section: tools/other -->
<!-- about: Python server with a web panel that records official RoboMaster livestreams, splits them by the match schedule, plays them in the browser and converts them to MP4. -->

A Python server with a web admin panel that records the official RoboMaster livestream at a chosen resolution. It uses the event schedule to start, stop and split recordings, and plays finished ones in the browser. It is not robot code. The author is GitHub user bismarckkk; no team is named.

[Repository](https://github.com/bismarckkk/RM-Live-Capture) · Python · license: not stated · last change 2025-05-28

## What you need

- Python (version not stated)
- Python packages from `backend/requirements.txt`
- FFmpeg, only for MP4 conversion
- Node.js and Yarn, only when building the web panel from source
- Network access to the official livestream and schedule data

## Build and run

1. Install Python, and FFmpeg if you want MP4 files.
2. Download `RM_Live_Capture.tar.gz` from the latest GitHub release and extract it.
3. In `backend`, run `pip install -r requirements.txt`.
4. Edit `config.py` in `backend`. Be sure to change the HTTP Basic login name and password.
5. Create the two storage folders whose paths are set in `config.py`.
6. Run `main.py` to start the server, then manage recordings in the web panel.
7. Optional: run `backend/video.py` to convert all `.m3u8` recordings to `.mp4`.
8. To build from source instead (not recommended by the author): clone the repository, run `yarn && yarn build` in `web`, copy everything in `web/dist` to `backend/static`, then continue from the `pip install` step.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/bismarckkk/RM-Live-Capture/blob/main/README.md) | Features, working principle and deployment steps, in Chinese |
| [`backend/`](https://github.com/bismarckkk/RM-Live-Capture/tree/main/backend) | Python server, including the recorder |
| `backend/main.py` | Starts the server |
| `backend/config.py` | Settings: login name and password, and the two storage paths |
| `backend/requirements.txt` | Python dependencies |
| `backend/video.py` | Optional script that converts all recordings to MP4 |
| [`web/`](https://github.com/bismarckkk/RM-Live-Capture/tree/main/web) | Source of the web admin panel, built with Yarn |

## Good to know

- It pulls the HLS stream and stores the original `.ts` segments without transcoding, to keep the load low. It writes its own `.m3u8` playlists for playback.
- Automatic start, stop and splitting depend on the official event schedule JSON. If DJI changes the format or address of the schedule or stream, the code will probably need an update.
- MP4 conversion does not re-encode the video, so the README describes it as fast with no CPU load.
- Batch upload to Bilibili may not work because of an unexplained upstream problem. The README suggests upgrading the Bilibili API package yourself.
- The README does not give the panel's address or port, the available resolutions, the disk space needed or the supported operating systems.
- No license is stated, so the terms for reuse and modification are unclear. Ask the author before redistributing it.
- The last change was on 2025-05-28. The README does not say which seasons or events it was tested with.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
