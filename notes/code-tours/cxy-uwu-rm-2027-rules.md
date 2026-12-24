# Code tour: rm-2027-rules: web app to search the RoboMaster 2027 rules, with AI chat (team not stated)

<!-- source: https://github.com/Cxy-UwU/rm-2027-rules -->
<!-- section: tools/other -->
<!-- about: Browser app that searches the Chinese RoboMaster 2027 rules, build specification and battery safety text, highlights hits in the PDF, and offers an AI chat with page citations. -->

A React and TypeScript web app, built with Vite, that runs in the browser. It shows two 2027 rule PDFs and a battery safety text, searches them by Chinese keyword, and offers an AI chat that cites pages. It looks complete; no robot code. Builds target GitHub, GitLab or Cloudflare Pages; a comment names a Tongji GitLab Pages site.

[Repository](https://github.com/Cxy-UwU/rm-2027-rules) · 2027 · license: not stated · commit `10a8e36` of 2026-12-16 · [README notes](../repos/cxy-uwu-rm-2027-rules.md)

## How it runs

1. Offline: `scripts/build_index.py` reads MinerU `content_list_merged.json` files and the battery Markdown, cleans LaTeX and HTML tables, copies the source documents to `public/`, and writes `public/data/rules_index.json` and `rm_dict.txt`.
2. Start-up: `src/main.tsx` mounts `App`. `src/App.tsx` fetches `data/rules_index.json`, restores local PDFs from IndexedDB, and loads the chat settings from `localStorage`.
3. Index: `RulesSearchEngine` in `src/lib/searchEngine.ts` first builds a MiniSearch index with a two-character fallback tokenizer. `initJieba()` then loads `jieba-wasm` and `rm_dict.txt` and rebuilds it.
4. Search: `src/components/SearchPanel.tsx` calls `engine.search()` with limit 40. It runs an AND query, adds an OR query if there are under 5 hits, then boosts exact substring matches by 1.5 or 2.2.
5. Jump: clicking a hit calls `handleSelectBlock` in `src/App.tsx`, which sets the active document and a `HighlightTarget` with page and `bbox`.
6. Display: `src/components/PdfViewer.tsx` renders pages near the viewport with `pdf.js` and draws the `bbox` (0 to 1000 scale) as an overlay. `src/components/MarkdownViewer.tsx` highlights a line number instead.
7. Chat: `src/components/ChatPanel.tsx` takes text and up to 4 images and calls `runLlmAgent` in `src/lib/llmClient.ts`, which posts to an OpenAI-compatible `/chat/completions` endpoint.
8. Tools: `executeLocalTool` in `src/lib/llmClient.ts` runs `search_rules`, `get_page`, `get_toc` and `view_rule_image` in the browser. The loop makes up to `MAX_ROUNDS` = 50 requests, the last one without tools.
9. Images: `view_rule_image` calls `renderPdfRegionToDataUrl` in `src/lib/pdfService.ts`, which renders a full page or cropped block as a JPEG of at most 1600 px per side. `runLlmAgent` adds it to the chat as a user message.
10. Answer: `renderAssistantContent` in `src/components/ChatPanel.tsx` turns `[[block_id|label]]` marks into buttons that jump to the cited block.

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/README.md) | Chinese summary: features, local run, index rebuild, Cloudflare Pages deployment |
| [`src/types.ts`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/src/types.ts) | Shared data types: `RulesIndex`, `RuleBlock`, `TocEntry`, `HighlightTarget`, `LlmConfig`, `ToolTrace` |
| [`src/App.tsx`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/src/App.tsx) | Main layout and state: document list, chapter list, viewer, search and chat tabs, mobile navigation, `DEFAULT_CONFIG` |
| [`src/lib/searchEngine.ts`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/src/lib/searchEngine.ts) | `RulesSearchEngine`, tokenizers, `normalizeQuery`, `SYNONYM_GROUPS`, result scoring |
| [`src/lib/llmClient.ts`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/src/lib/llmClient.ts) | `SYSTEM_PROMPT`, `TOOLS`, `executeLocalTool`, `buildEndpoint`, and the `runLlmAgent` loop |
| [`src/lib/pdfService.ts`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/src/lib/pdfService.ts) | PDF loading and cache, local PDF storage in IndexedDB, page-to-JPEG rendering, image compression |
| [`src/components/SearchPanel.tsx`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/src/components/SearchPanel.tsx) | Search box, document filter, sample queries, hit cards with marked terms |
| [`src/components/ChatPanel.tsx`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/src/components/ChatPanel.tsx) | Chat window, image paste, drop and camera input, stop button, tool traces, citation buttons |
| [`src/components/PdfViewer.tsx`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/src/components/PdfViewer.tsx) | PDF page cards, zoom and pinch, page navigation, highlight box (middle of the file was cut in the source read here) |
| [`src/components/MarkdownViewer.tsx`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/src/components/MarkdownViewer.tsx) | Line-numbered view of the battery safety text |
| [`src/components/SettingsModal.tsx`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/src/components/SettingsModal.tsx) | Form for API key, base URL, model name and proxy option |
| [`scripts/build_index.py`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/scripts/build_index.py) | Offline index builder: `SOURCES`, `RM_DICT_WORDS`, text cleaning, heading detection, sample query check (a short part was cut) |
| [`public/data/`](https://github.com/Cxy-UwU/rm-2027-rules/tree/10a8e36500c40558504e30df45b00a42e9a6c293/public/data) | Generated data: `rules_index.json`, `rm_dict.txt`, `battery_safety.md` |
| [`functions/api/proxy.ts`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/functions/api/proxy.ts) | Optional Cloudflare Pages function that forwards chat requests to avoid browser CORS blocks |
| [`.github/workflows/deploy.yml`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/.github/workflows/deploy.yml) | GitHub Pages build and deployment on push to `main`, Node 22; comments describe the custom domain setup |
| [`.gitlab-ci.yml`](https://github.com/Cxy-UwU/rm-2027-rules/blob/10a8e36500c40558504e30df45b00a42e9a6c293/.gitlab-ci.yml) | GitLab Pages build on `node:22-alpine`, using the npmmirror package registry |

## To run it on your robot

- Source paths: change `ROOT_SRC` in `scripts/build_index.py`. It is fixed to `/Users/xy/Desktop/SP/rules`, and `PROJECT_DIR` expects the repository in a subfolder named `rm-rules-web`.
- New rule version: edit titles, PDF names, `pageOffset`, `hasBackCover` and `contentJson` in `SOURCES` in `scripts/build_index.py`. Run MinerU on the PDFs first; this repository has no script for that step.
- Page counts in the prompt: `SYSTEM_PROMPT` in `src/lib/llmClient.ts` states 142 pages for the competition rules and 89 for the build specification. Update both when the PDFs change.
- Adding a document: besides `SOURCES`, extend the `doc` enums in `TOOLS` and the list in `SYSTEM_PROMPT` in `src/lib/llmClient.ts`, and `getDocIcon` in `src/App.tsx`.
- English use: interface text is written directly in Chinese in `src/App.tsx` and `src/components/`. The prompt and tool descriptions in `src/lib/llmClient.ts` are Chinese too. There is no translation layer.
- English documents: replace the chapter pattern in `infer_heading_level` and the terms in `RM_DICT_WORDS` in `scripts/build_index.py`, plus `SYNONYM_GROUPS` in `src/lib/searchEngine.ts`.
- AI provider: change `DEFAULT_CONFIG` in `src/App.tsx`; fallbacks are repeated in `llmClient.ts`, `SettingsModal.tsx` and `ChatPanel.tsx`. `buildEndpoint` adds `/v1/chat/completions` to a plain base URL, except DeepSeek's.
- Hosting: set your own domain in the GitHub Pages settings, since the comments in `.github/workflows/deploy.yml` name the author's. `base` is `./` in `vite.config.ts`, so files load from relative paths.

## Worth reusing

- `src/lib/searchEngine.ts`: Chinese search with domain words and synonyms in the browser. Needs `minisearch`, `jieba-wasm` and an index in the `RulesIndex` format.
- `scripts/build_index.py`: turns MinerU PDF output into clean text blocks with page, section path and box. Uses only the Python standard library.
- `src/lib/llmClient.ts`: browser tool-calling loop for OpenAI-compatible APIs, with image results sent as a user message. Depends on `RulesSearchEngine` and `pdfService.ts`.
- `src/lib/pdfService.ts`: PDF cache, local file override in IndexedDB, and page or region to JPEG. Depends on `pdfjs-dist`.
- `renderAssistantContent` in `src/components/ChatPanel.tsx`: converts citation marks in AI answers to clickable buttons. Depends on `marked`; add HTML sanitizing.
- `RM_DICT_WORDS` in `scripts/build_index.py`, also written to `public/data/rm_dict.txt`: a list of Chinese RoboMaster terms for word splitting.

## Watch out

- `functions/api/proxy.ts` forwards POST requests to any http or https address in `X-Target-URL`, with no login or allowed-host list. A public deployment is an open proxy.
- The API key is stored as plain text in `localStorage`. With the proxy option on, it also passes through `/api/proxy`, although the settings window says it is not uploaded to any server.
- `ChatPanel.tsx` inserts `marked` output with `dangerouslySetInnerHTML` and no visible sanitizing. Harmful HTML in an AI answer could run in the page that holds the API key.
- `/api/proxy` is a Cloudflare Pages function. The GitHub Pages and GitLab Pages builds publish only static files, so the proxy option will not work there.
- For the battery document, `get_page` ignores the page number and returns up to 60 search hits for the Chinese word for battery. Its log calls this the full text, so lines can be missing.
- `scripts/build_index.py` copies a PDF only if the target file does not exist. After a rules update, delete the old file in `public/pdfs/`, or the new index will point into the old PDF.
- The rules are V1.0.0, with 20261015 in the PDF file names. Check for newer official versions before relying on an answer. The supplied file list shows no `public/pdfs/` folder, so confirm the PDFs are present.
- No license is stated. `clean_for_search` in `build_index.py` and `normalizeQuery` in `searchEngine.ts` must follow the same character rules; changing only one can make searches miss text.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
