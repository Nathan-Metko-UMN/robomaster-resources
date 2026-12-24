# QuarkPan: unofficial Python client and command-line tool for Quark cloud drive

<!-- source: https://github.com/lich0821/QuarkPan -->
<!-- section: tools/translation -->
<!-- about: Unofficial Python 3.8+ library and command-line tool for Quark cloud drive that saves share links to your own drive, singly or in batches, and downloads files. -->

Python library and CLI by GitHub user lich0821 for the Quark cloud drive (pan.quark.cn). It lists, searches, uploads, downloads and shares files, and saves other people's share links to your own drive. It is not robot code; its use here is fetching files that are shared through Quark links.

[Repository](https://github.com/lich0821/QuarkPan) · Python · license: MIT · last change 2025-11-29

## What you need

- Python 3.8 or newer
- Windows, macOS or Linux; UTF-8 terminal recommended
- Quark account, plus the Quark phone app for QR login
- httpx >=0.24.0, pydantic >=2.0.0
- typer >=0.9.0, rich >=13.0.0
- qrcode >=7.4.0, tqdm >=4.65.0
- pytest >=7.0.0 and pytest-asyncio >=0.21.0 for development only
- 512 MB or more of free memory suggested

## Build and run

1. Install with `pip install quarkpan`. From source: clone the repository, run `pip install -r requirements.txt`, then `pip install -e .` to get the `quarkpan` command.
2. Log in with `quarkpan auth login` and scan the QR code with the Quark app. The code is shown in the terminal and saved as `config/qr_code.png`.
3. If QR login fails, run `quarkpan auth login --method simple` and paste a cookie copied from your browser. Check with `quarkpan auth status`.
4. Save a share link to your drive: `quarkpan save "https://pan.quark.cn/s/abc123" --folder "/target" --save-all --wait`.
5. Save several links at once: `quarkpan batch-save "URL1" "URL2" --folder "/target"`.
6. Find file IDs with `quarkpan ls`, `quarkpan ls --folder-id FOLDER_ID` or `quarkpan search "keyword"`.
7. Download with `quarkpan download FILE_ID --output "local_path"`, or get a direct link with `quarkpan download get FILE_ID`.
8. Run `quarkpan` with no arguments for the interactive file browser. In a source clone with the requirements installed, `python cli.py --help` works without installing the package.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/lich0821/QuarkPan/blob/master/README.md) | Full usage guide, mostly Chinese, with English commands and code |
| [`cli.py`](https://github.com/lich0821/QuarkPan/blob/master/cli.py) | Script entry point for the command-line tool |
| [`quark_client/client.py`](https://github.com/lich0821/QuarkPan/blob/master/quark_client/client.py) | Main QuarkClient class for use from Python |
| [`quark_client/auth/`](https://github.com/lich0821/QuarkPan/tree/master/quark_client/auth) | QR code login and manual cookie login |
| [`quark_client/core/api_client.py`](https://github.com/lich0821/QuarkPan/blob/master/quark_client/core/api_client.py) | HTTP client that wraps the Quark API |
| [`quark_client/services/share_service.py`](https://github.com/lich0821/QuarkPan/blob/master/quark_client/services/share_service.py) | Creating, parsing and saving share links |
| [`quark_client/services/file_download_service.py`](https://github.com/lich0821/QuarkPan/blob/master/quark_client/services/file_download_service.py) | File download |
| [`quark_client/services/batch_share_service.py`](https://github.com/lich0821/QuarkPan/blob/master/quark_client/services/batch_share_service.py) | Batch creation of share links |
| [`quark_client/cli/commands/`](https://github.com/lich0821/QuarkPan/tree/master/quark_client/cli/commands) | One file per group of CLI commands |
| [`quark_client/cli/interactive.py`](https://github.com/lich0821/QuarkPan/blob/master/quark_client/cli/interactive.py) | Interactive terminal interface |
| [`examples/basic_usage.py`](https://github.com/lich0821/QuarkPan/blob/master/examples/basic_usage.py) | Demo of login, file list, search, storage information and share list |
| [`examples/share_save_demo.py`](https://github.com/lich0821/QuarkPan/blob/master/examples/share_save_demo.py) | Demo of creating and saving share links |

## Good to know

- Share links are first saved to your own Quark drive, then downloaded from there, so you need an account and enough free space in it.
- The README warns that Quark can change its API at any time and break features, and that request rate limits may apply.
- Login cookies are kept in `config/cookies.json`. They expire, after which you log in again. Keep this file private and out of version control.
- The README says cookies are stored encrypted in one place and calls basic encryption optional in another. Treat the file as unprotected until you check the code.
- For a link with a password, the Python call `client.shares.save_shared_files(share_url=..., password=..., target_folder_id="0")` takes it as an argument. The README shows no password option for `quarkpan save`.
- The README lists resumable transfers for large files but gives no command or option for it.
- `quarkpan batch-share` does not download. It creates share links for your own folders; with no options, for every subfolder of the third-level folders in your drive. Preview with `--dry-run` first.
- MIT license. The README also says the project is for study and personal use, not commercial use, and asks users to follow Quark's terms of service.
- The file list shows no test folder, although the README names pytest as a development dependency. The last change was on 2025-11-29.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
