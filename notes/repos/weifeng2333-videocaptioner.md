# VideoCaptioner: desktop app and CLI to transcribe, translate and burn in video subtitles

<!-- source: https://github.com/WEIFENG2333/VideoCaptioner -->
<!-- section: tools/translation -->
<!-- about: Desktop app and CLI that download a video, transcribe its speech, translate the subtitles and add them to the video, with free engines that need no API key. -->

Python tool by GitHub user WEIFENG2333 that turns speech in a video into subtitles, cleans them up, translates them and writes them into the video. It is general software, not robot code; a team could use it to read Chinese RoboMaster videos. It installs as a finished package with a GUI and a CLI.

[Repository](https://github.com/WEIFENG2333/VideoCaptioner) · Python · license: GPL-3.0 · last change 2026-09-12

## What you need

- Python with `pip` (the README gives no version; check `pyproject.toml`)
- Windows installer from the Releases page, or a macOS install script, as alternatives to `pip`
- Optional: API key for any OpenAI-compatible LLM service, only for subtitle cleanup and LLM translation
- Optional: `uv`, to run from source

## Build and run

1. Install the CLI and the desktop app: `pip install videocaptioner`
2. Open the desktop app: `videocaptioner-gui`, or `videocaptioner` with no arguments
3. Download an online video (YouTube, Bilibili and others): `videocaptioner download "<video URL>"`
4. Transcribe with the free engine, no key needed: `videocaptioner transcribe video.mp4 --asr bijian`
5. Translate subtitles to English with free Bing: `videocaptioner subtitle input.srt --translator bing --target-language en`
6. Put the subtitles into the video: `videocaptioner synthesize video.mp4 -s subtitle.srt`
7. For LLM features, run `videocaptioner config set` for `llm.api_key`, `llm.api_base` and `llm.model` (README example: `gpt-4o-mini`), then check with `videocaptioner config show`
8. Or run all stages on a local video: `videocaptioner process video.mp4 --target-language en`. This includes subtitle cleanup, which uses the LLM, so set the key first

## Where things are

| Path | What is there |
|---|---|
| [`docs/en/guide/getting-started.md`](https://github.com/WEIFENG2333/VideoCaptioner/blob/master/docs/en/guide/getting-started.md) | English getting started guide |
| [`docs/en/guide/configuration.md`](https://github.com/WEIFENG2333/VideoCaptioner/blob/master/docs/en/guide/configuration.md) | English configuration guide |
| [`docs/en/guide/faq.md`](https://github.com/WEIFENG2333/VideoCaptioner/blob/master/docs/en/guide/faq.md) | English FAQ |
| [`docs/en/config/`](https://github.com/WEIFENG2333/VideoCaptioner/tree/master/docs/en/config) | English pages on speech recognition, cookies, LLM and translator settings |
| [`docs/cli.md`](https://github.com/WEIFENG2333/VideoCaptioner/blob/master/docs/cli.md) | Full CLI reference; no English version appears in the file list |
| [`docs/en/dev/architecture.md`](https://github.com/WEIFENG2333/VideoCaptioner/blob/master/docs/en/dev/architecture.md) | English architecture page for developers |
| [`videocaptioner/cli/commands/`](https://github.com/WEIFENG2333/VideoCaptioner/tree/master/videocaptioner/cli/commands) | Python files for the CLI commands, such as `transcribe.py` and `subtitle.py` |
| [`videocaptioner/core/asr/`](https://github.com/WEIFENG2333/VideoCaptioner/tree/master/videocaptioner/core/asr) | Speech recognition engines and audio chunking |
| [`videocaptioner/core/prompts/`](https://github.com/WEIFENG2333/VideoCaptioner/tree/master/videocaptioner/core/prompts) | LLM prompts for splitting, cleanup and translation |
| [`resource/subtitle_style/`](https://github.com/WEIFENG2333/VideoCaptioner/tree/master/resource/subtitle_style) | Four subtitle style presets in JSON |
| [`skills/SKILL.md`](https://github.com/WEIFENG2333/VideoCaptioner/blob/master/skills/SKILL.md) | Skill file that lets Claude Code call the tool |
| [`tests/`](https://github.com/WEIFENG2333/VideoCaptioner/tree/master/tests) | Tests, including speech recognition, translation, CLI and dubbing |

## Good to know

- Contains no robot code, CAD or electronics. Its use to a RoboMaster team is making Chinese videos readable.
- Free without setup: `bijian` speech recognition and Bing or Google translation. `jianying` recognition is also listed as free. Other engines are `faster-whisper`, `whisper-api` and `whisper-cpp`.
- Pipeline order: speech recognition, subtitle splitting, LLM cleanup, translation, video output. It uses word-level timestamps and voice activity detection.
- The README claims high recognition accuracy but gives no measurements, and does not mention technical vocabulary. Check RoboMaster terms by hand.
- Settings priority: command line arguments, then `VIDEOCAPTIONER_*` environment variables, then the config file, then defaults.
- The `synthesize` command supports soft subtitles (a separate track) and hard subtitles (burned into the picture). The `dub` command makes a dubbed audio track or video from subtitles.
- The README is in Chinese, but there are English docs under `docs/en/` and an `en_US` interface translation file in `resource/translations/`.
- The README does not state the Python version, hardware needs, processing speed or usage limits of the free services.
- License is GPL-3.0. Last change listed is 2026-09-12.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
