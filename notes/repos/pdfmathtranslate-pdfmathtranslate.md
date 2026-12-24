# PDFMathTranslate (pdf2zh): PDF translator with a graphical interface, no API key needed

<!-- source: https://github.com/PDFMathTranslate/PDFMathTranslate -->
<!-- section: tools/translation -->
<!-- about: Known problems and fixes from the issue threads of PDFMathTranslate/PDFMathTranslate. -->

Translates whole PDFs and writes a translated and a side-by-side file. Google by default; DeepL, Ollama and OpenAI optional. CLI (-li source, -lo target), local GUI, Docker or Windows EXE. Version 2.0 has its own repo, PDFMathTranslate-next.

[Repository](https://github.com/PDFMathTranslate/PDFMathTranslate) · Python · license: AGPL-3.0 · last change 2026-12-24

## Known problems and fixes

- **Which repository should a new user install from: is this one still developed?** Version 2.0 moved to PDFMathTranslate/PDFMathTranslate-next. The old backend gets no new features. BabelDOC is the core library, but it promises compatibility only with pdf2zh, so build your own tools on the pdf2zh 2.0 HTTP or Python API. ([issue 586](https://github.com/PDFMathTranslate/PDFMathTranslate/issues/586))
- **Docker image v1.9.0 exits at start: ImportError: libgthread-2.0.so.0: cannot open shared object file** The image lacks libglib2.0-0. Build your own: FROM byaidu/pdf2zh:v1.9.0, then RUN apt update && apt install -y libglib2.0-0. One user's build failed on an apt cache script error. In issue 538, changing libglib2.0-0 to libglib2.0-dev in the Dockerfile and rebuilding was confirmed to work. ([issue 521](https://github.com/PDFMathTranslate/PDFMathTranslate/issues/521))
- **Font download from timelic/source-han-serif fails, so Chinese text does not show** Confirmed: edit download_remote_fonts in high_level.py to return a local font, e.g. C:/Windows/Fonts/simhei.ttf on Windows. Also suggested, not confirmed: download SourceHanSerifCN-Regular.ttf and put its path in NOTO_FONT_PATH in the config file. ([issue 567](https://github.com/PDFMathTranslate/PDFMathTranslate/issues/567))
- **pdf2zh file.pdf -s deepseek:deepseek-chat fails even though an API key was exported** Set DEEPSEEK_API_KEY, not OPENAI_API_KEY, and make sure it is not null in ~/.config/PDFMathTranslate/config.json. Confirmed working. It was over twice as slow as Google; a reply says more threads do not help because the API limits request rate. ([issue 490](https://github.com/PDFMathTranslate/PDFMathTranslate/issues/490))
- **Windows: DLL load failed while importing onnx_cpp2py_export (DLL initialization routine failed)** First advice is the latest Microsoft Visual C++ runtime and 64-bit Python, but neither fixed it for this user. The packaged pdf2zh-v1.9.5-with-assets-win64.zip from the releases page did work. ([issue 611](https://github.com/PDFMathTranslate/PDFMathTranslate/issues/611))
- **Some formulas get translated or garbled instead of being kept as they are** Add the formula font to the font filter, e.g. -f ".*MT2". Find the font name in a PDF editor such as WPS edit mode. Confirmed. Avoid adding .*Ital if the book has italic body text, since all italic text is then skipped. Leave -c at its default. ([issue 217](https://github.com/PDFMathTranslate/PDFMathTranslate/issues/217))
- **Scanned or image-only PDFs fail to translate or show ghosted text** Not supported: the authors said image PDFs cannot be translated and OCR was not built. In issue 722 the babeldoc backend rejected a PDF as scanned, and a reply said OCR-processed scans are not supported either. That same file did translate with babeldoc switched off. ([issue 19](https://github.com/PDFMathTranslate/PDFMathTranslate/issues/19))
- **Text inside tables is left untranslated; can it be forced?** No switch exists. Tables are skipped because cell borders are not detected reliably and neighbouring cells get merged. The authors hoped to add support in the new backend but gave no date, and will not change the old one. ([issue 440](https://github.com/PDFMathTranslate/PDFMathTranslate/issues/440))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
