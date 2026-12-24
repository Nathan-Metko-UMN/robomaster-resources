# feishu2md: command-line and web tool that saves Feishu (Lark) documents as Markdown

<!-- source: https://github.com/Wsine/feishu2md -->
<!-- section: tools/translation -->
<!-- about: Go tool that downloads Feishu (Lark) documents, folders and wikis as Markdown files; needs a Feishu app ID and secret, and does not translate. -->

Go tool that downloads Feishu/Lark documents through the official API and writes Markdown files. It handles one document, a whole folder, or a whole wiki. It is a general utility, not robot code. The original author no longer uses Feishu, and the project is now community maintained.

[Repository](https://github.com/Wsine/feishu2md) · Go · license: MIT · last change 2025-12-02

## What you need

- Feishu account with access to the developer console
- Self-built Feishu app: App ID and App Secret
- App permissions: `docx:document:readonly`, `docs:document.media:download`, `drive:file:readonly`, `wiki:wiki:readonly`
- Prebuilt executable from the GitHub Releases page (major platforms), or Docker for the web version

## Build and run

1. In the Feishu developer console (https://open.feishu.cn/app), create a self-built app; the descriptive details can be anything.
2. Under permission management, enable the four permissions listed in needs, then copy the App ID and App Secret from the credentials page.
3. Download the executable for your platform from https://github.com/Wsine/feishu2md/releases and put it on your PATH.
4. Save the credentials: `feishu2md config --appId <your_id> --appSecret <your_secret>`. Run `feishu2md config` alone to see the config file path and check the values.
5. One document: `feishu2md dl "https://domain.feishu.cn/docx/docxtoken"`. Add `-o <dir>` to choose the output directory (default `./`).
6. Whole folder: `feishu2md dl --batch -o output_directory "https://domain.feishu.cn/drive/folder/foldertoken"`
7. Whole wiki, using the URL of its settings page: `feishu2md dl --wiki -o output_directory "https://domain.feishu.cn/wiki/settings/123456789101112"`
8. Web version: `docker run -it --rm -p 8080:8080 -e FEISHU_APP_ID=<your id> -e FEISHU_APP_SECRET=<your secret> -e GIN_MODE=release wwwsine/feishu2md`, then open port 8080 and paste a document link.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Wsine/feishu2md/blob/main/README.md) | Setup, permissions and usage (Chinese; the command help text is in English) |
| [`cmd/`](https://github.com/Wsine/feishu2md/tree/main/cmd) | Command-line program: `main.go`, `config.go`, `download.go` |
| [`core/client.go`](https://github.com/Wsine/feishu2md/blob/main/core/client.go) | Feishu API client |
| [`core/parser.go`](https://github.com/Wsine/feishu2md/blob/main/core/parser.go) | Conversion of Feishu document content to Markdown |
| [`core/config.go`](https://github.com/Wsine/feishu2md/blob/main/core/config.go) | Configuration handling |
| [`web/`](https://github.com/Wsine/feishu2md/tree/main/web) | Web version: `main.go`, `download.go` and an HTML template |
| [`testdata/`](https://github.com/Wsine/feishu2md/tree/main/testdata) | Three pairs of sample document JSON and Markdown; shows what the output looks like |
| [`Makefile`](https://github.com/Wsine/feishu2md/blob/main/Makefile) | Build file; its targets are not described in the README |
| [`Dockerfile`](https://github.com/Wsine/feishu2md/blob/main/Dockerfile) | Container image definition |

## Good to know

- It does not translate. The Markdown stays in the source language, so translation is a separate step.
- For single documents and folders, the README gets the link by turning on link sharing so anyone on the internet with the link can read. Another team's document may therefore need its owner to enable sharing.
- Wiki download needs the wiki settings page URL, not a normal page link. The README does not say whether this works for a wiki your team does not manage.
- Folder download is not supported in the Docker version. Use the command-line version for bulk work.
- Old-format Feishu documents are not supported in the current version. The `v1_support` branch and release v1.4.0 still handle them but are no longer maintained.
- The GitHub description says the project is looking for a maintainer. Last change listed: 2025-12-02.
- The README gives no steps for building from source and no list of document elements that fail to convert. `--dump` saves the raw API JSON, which helps when checking bad output.
- The README gives the Docker address as https://127.0.0.1:8080, but the shown command sets up no TLS. If that fails, try http.
- MIT license: use and modification are allowed if the copyright and license notice are kept. This covers the tool, not the documents you download.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
