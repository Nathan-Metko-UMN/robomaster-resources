# BaiduPCS-Go: command-line client for Baidu Pan (qjfoidnh fork, v4.0.2)

<!-- source: https://github.com/qjfoidnh/BaiduPCS-Go -->
<!-- section: tools/translation -->
<!-- about: Unofficial command-line client for Windows, macOS and Linux that saves Baidu Pan share links to your own drive and downloads them with resume. -->

Unofficial Go command-line client for Baidu Pan, the cloud drive behind many Chinese share links. Not robot code. It saves shared files to your own drive, then downloads, uploads and manages them. Continues iikira's v3.6.2; latest listed release is v4.0.2 (2026-08-21).

[Repository](https://github.com/qjfoidnh/BaiduPCS-Go) · Go · license: Apache-2.0 · last change 2026-09-09

## What you need

- A Baidu account with access to Baidu Pan
- Browser cookies from the Baidu Pan home page, or the BDUSS and STOKEN values
- Windows, macOS or Linux; Android and iOS are possible but not recommended
- A terminal using UTF-8; on Windows use Command Prompt or PowerShell, not Git Bash
- Go toolchain, only if you build from source

## Build and run

1. Get a prebuilt program from the Lanzou file host linked in the README (password `4pix`), or build from source with `go build`.
2. To cross-compile, set the target first, for example `GOOS=windows GOARCH=amd64 CGO_ENABLED=0 go build`. `go tool dist list` shows all targets.
3. Log in with cookies copied from the Baidu Pan home page (recommended): `BaiduPCS-Go login -cookies="<Cookies>"`. Alternative: `BaiduPCS-Go login -bduss=<BDUSS> -stoken=<STOKEN>`.
4. Free account: set `max_parallel` and `max_download_load` to 1, for example `BaiduPCS-Go config set -max_parallel 1`.
5. Choose the local download folder, with forward slashes: `BaiduPCS-Go config set -savedir D:/Downloads`.
6. Go to the target drive folder with `BaiduPCS-Go cd /<folder>`, then save the share there: `BaiduPCS-Go transfer <share link> <code>`. A link ending in `?pwd=<code>` also works.
7. List the drive with `BaiduPCS-Go ls`, then fetch a file or a whole folder with `BaiduPCS-Go d <path>`.
8. Started without arguments, the program opens an interactive shell. Leave out the `BaiduPCS-Go` prefix there; Tab completes commands and paths.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/qjfoidnh/BaiduPCS-Go/blob/main/README.md) | Full command reference, changelog, beginner tutorial and known problems, in Chinese |
| [`main.go`](https://github.com/qjfoidnh/BaiduPCS-Go/blob/main/main.go) | Program entry point |
| [`internal/pcscommand/`](https://github.com/qjfoidnh/BaiduPCS-Go/tree/main/internal/pcscommand) | One file per command group, such as login.go, transfer.go, download.go and upload.go |
| [`internal/pcsconfig/`](https://github.com/qjfoidnh/BaiduPCS-Go/tree/main/internal/pcsconfig) | Configuration and Baidu account handling |
| [`internal/pcsfunctions/`](https://github.com/qjfoidnh/BaiduPCS-Go/tree/main/internal/pcsfunctions) | Download, upload and captcha logic behind the commands |
| [`baidupcs/`](https://github.com/qjfoidnh/BaiduPCS-Go/tree/main/baidupcs) | Baidu Pan API calls: files, shares, transfer, quota, recycle bin |
| [`baidupcs/pcserror/`](https://github.com/qjfoidnh/BaiduPCS-Go/tree/main/baidupcs/pcserror) | API error definitions, useful when a command returns an error code |
| [`requester/`](https://github.com/qjfoidnh/BaiduPCS-Go/tree/main/requester) | HTTP client plus the downloader and uploader |
| [`docs/`](https://github.com/qjfoidnh/BaiduPCS-Go/tree/main/docs) | Notes on the Baidu file and structured data APIs, with error lists |
| [`build.sh`](https://github.com/qjfoidnh/BaiduPCS-Go/blob/main/build.sh) | Build script |
| [`.github/workflows/main.yml`](https://github.com/qjfoidnh/BaiduPCS-Go/blob/main/.github/workflows/main.yml) | GitHub Actions workflow |

## Good to know

- It does not download faster than the official client. On a free account, more than 1 thread soon triggers throttling to near zero speed in every client, for hours to days.
- For paid SVIP accounts the README advises `max_parallel` of 10 to 20 and `max_download_load` of 1 to 2.
- `transfer` always saves into the current drive folder; you cannot name another one. v4.0.2 adds `--fs_id` to pick single files from a share.
- Username and password login is no longer maintained. STOKEN must come from the Baidu Pan page itself and is not the same as bdstoken. Cookies and BDUSS give account access, so keep them private.
- Downloads can resume. Uploads cannot since v4.0.0. The largest single upload is 128 GB.
- Baidu interface changes have broken it before: v3.9.8 repaired uploads and downloads, v4.0.1 repaired `ls`. Run `BaiduPCS-Go update` first when a command fails.
- Hash-based instant-transfer links no longer work, so `export` has no practical use. Files already present in the download folder are skipped unless you pass `--ow`.
- An MD5 check can fail on a good file. Checking is off by default since v3.7. For uploads outside China, v4.0.0 added `proxy_hostnames` to route `pan.baidu.com` through a proxy in China.
- Apache-2.0 license. The README does not state the Go version needed now (the v3.9.0 entry says 1.18; see `go.mod`) or how to get a Baidu account from abroad.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
