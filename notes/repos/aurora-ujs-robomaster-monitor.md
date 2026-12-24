# robomaster-monitor: Feishu alerts for new RoboMaster forum posts (Aurora, Jiangsu Univ.)

<!-- source: https://github.com/Aurora-UJS/robomaster-monitor -->
<!-- section: tools/other -->
<!-- about: Go program that checks the RoboMaster forum through headless Chrome, records articles in SQLite and sends Feishu (Lark) bot cards for new posts. -->

Go program that logs in to the RoboMaster forum with headless Chrome, compares the article list with a SQLite history, and sends a Feishu (Lark) bot card for each new open-source post. It is a team information tool, not robot code. Published by Aurora of Jiangsu University; the README describes v2.0.

[Repository](https://github.com/Aurora-UJS/robomaster-monitor) · Go · AURORA (Jiangsu University) · license: not stated · last change 2026-02-06

## What you need

- Go 1.21 or newer (recommended)
- Google Chrome or Chromium
- SQLite 3
- chromedp (Go browser automation library)
- RoboMaster forum account with password login
- Feishu (Lark) bot
- Always-on PC or server, ideally on a residential IP address

## Build and run

1. Clone the repository and enter it: `git clone https://github.com/Aurora-UJS/robomaster-monitor.git`, then `cd robomaster-monitor`. The README's own clone command points to `Xlqmu/robomaster-monitor`.
2. Rename `config/param.example.toml` to `config/param.toml` and replace the example values with your own.
3. Fetch dependencies: `go mod tidy`
4. Build: `go build -o monitor main.go`. Cross-compile if the target machine has a different architecture.
5. Start it: `./monitor`
6. To keep it running on Linux, use systemd or `nohup ./monitor > output.log 2>&1 &`
7. If login fails on a cloud server, set `headless = false` in `config/param.toml` on a local PC, run `go run main.go`, wait for the login to succeed, then stop with Ctrl+C.
8. Copy the resulting `config/cookies.json` to the server's `config/` folder, set `headless = true` there and restart the program.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Aurora-UJS/robomaster-monitor/blob/master/README.md) | Setup, forum access problems and deployment advice, in Chinese |
| [`main.go`](https://github.com/Aurora-UJS/robomaster-monitor/blob/master/main.go) | Entry point that runs the fetch, compare and notify sequence |
| `internal/crawler/fetch.go` | Browser automation, login and article list parsing |
| `internal/notifier/feishu.go` | Formats and sends Feishu messages; start here to add another chat service |
| `internal/storage/db.go` | SQLite operations and article history |
| `config/param.example.toml` | Example configuration to copy to param.toml |
| [`data/`](https://github.com/Aurora-UJS/robomaster-monitor/tree/master/data) | Holds articles.db, which the program creates |

## Good to know

- Feishu is the only notification channel described. Support for other channels is an open TODO, so a team on Slack or Discord would have to write its own notifier.
- The README suggests checking every 5 minutes. Checking once per minute triggered the forum's slider CAPTCHA, which the program cannot solve. The authors also saw redirects after about 10 successful fetches (roughly 10 min).
- Data center IP addresses, such as GitHub Actions, may time out or be blocked after a few successful runs. The README calls a proxy with a residential IP the most reliable long-term fix; it also suggests a personal VPS or an always-on PC.
- The program is built to look like a human user: random 300 ms to 2 s delays, 50 to 150 ms per typed character, scrolling, a Chrome 131 user agent and a disabled automation flag. Check the forum's rules and the risk to your account first.
- Saved cookies expire, so the local login and upload to the server must be repeated from time to time.
- Pinned posts are recognized by an SVG icon in the title area. A forum redesign could break this check, the login steps or the article parsing.
- Storing articles in SQLite prevents repeat alerts and avoids false detections when forum posts are deleted.
- No Dockerfile is provided; containerization is an open TODO. The README does not list the configuration keys or include a systemd service file.
- No license is stated, so reuse terms are unclear. Last change was 2026-02-06.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
