# rm-2027-rules: RoboMaster 2027 rules search web app with AI assistant (team not stated)

<!-- source: https://github.com/Cxy-UwU/rm-2027-rules -->
<!-- section: tools/other -->
<!-- about: Static web app to search three official RoboMaster 2027 documents in Chinese, with highlights on the PDF page and optional AI chat that cites the source. -->

A static web app for reading and searching three official RoboMaster 2027 documents in the browser. It combines a document viewer, Chinese keyword search, and an optional LLM chat that looks up the source text. It is not robot code. The author's team and the project's completeness are not stated.

[Repository](https://github.com/Cxy-UwU/rm-2027-rules) · TypeScript · 2027 · license: not stated · last change 2026-12-16 · **[Code tour](../code-tours/cxy-uwu-rm-2027-rules.md)**

## What you need

- Node.js with npm (version not stated in the README)
- A web browser
- Libraries named in the README: `pdf.js`, `jieba-wasm`, `MiniSearch`
- Optional, for chat: your own API key for any OpenAI-compatible service
- Optional, for hosting: a Cloudflare Pages account

## Build and run

1. Install dependencies: `npm install`
2. Start the local development server: `npm run dev`
3. To use chat, enter your OpenAI-compatible API details in the LLM settings on the web page.
4. If the source documents change, rebuild the search index: `npm run build:index`
5. To deploy on Cloudflare Pages, set the build command to `npm run build` and the output directory to `dist`.
6. If the API provider blocks browser requests (CORS), enable the proxy option in the LLM settings. On Cloudflare Pages it is served at `/api/proxy`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/Cxy-UwU/rm-2027-rules/blob/main/README.md) | Feature list, local run, index rebuild and deployment steps, in Chinese |
| `functions/api/proxy.ts` | Stateless Cloudflare Pages proxy that forwards chat API requests |
| [`package.json`](https://github.com/Cxy-UwU/rm-2027-rules/blob/main/package.json) | npm package file; check it for scripts and dependency versions |
| [`src/`](https://github.com/Cxy-UwU/rm-2027-rules/tree/main/src) | Source folder; contents not listed |
| [`scripts/`](https://github.com/Cxy-UwU/rm-2027-rules/tree/main/scripts) | Scripts folder; contents not listed |
| [`public/`](https://github.com/Cxy-UwU/rm-2027-rules/tree/main/public) | Public folder; contents not listed |
| [`vite.config.ts`](https://github.com/Cxy-UwU/rm-2027-rules/blob/main/vite.config.ts) | Vite build configuration |
| [`.gitlab-ci.yml`](https://github.com/Cxy-UwU/rm-2027-rules/blob/main/.gitlab-ci.yml) | GitLab CI configuration |

## Good to know

- The README mentions no English interface or translated rules. Search is built for Chinese keywords, so a reader without Chinese would need separate translation.
- The left column switches documents and chapters, the center shows the PDF (or Markdown for the battery safety specification), and the right column holds search and chat.
- Clicking a search result or a chat citation opens the matching page and draws a pulsing highlight box on the original PDF, using `bbox` coordinates from the MinerU document parser.
- Search uses BM25 ranking with prefix and substring matching, plus a dictionary of RoboMaster terms for Chinese word splitting. HTML tables, escape characters and split LaTeX numbers are cleaned first.
- The chat model calls three tools in the browser to check the source text: `search_rules`, `get_page` and `get_toc`. No accuracy tests are reported.
- The API key is stored only in the browser's `localStorage`. The optional proxy is described as stateless.
- No license is stated, so reuse terms are unknown.
- The repository was created and last changed on 2026-12-16. The README does not give the versions of the rule documents, so compare them with the current official releases.
- The README does not explain how to parse a new PDF with MinerU before rebuilding the index.

*Written and checked by AI from the README, the file list, December 2026. The code was not run.*
