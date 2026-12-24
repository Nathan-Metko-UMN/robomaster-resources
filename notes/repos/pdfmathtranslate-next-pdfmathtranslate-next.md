# PDFMathTranslate-next: translate PDFs and keep the layout

<!-- source: https://github.com/PDFMathTranslate-next/PDFMathTranslate-next -->
<!-- section: tools/translation -->
<!-- about: Known problems and fixes from the issue threads of PDFMathTranslate-next/PDFMathTranslate-next. -->

Scientific PDF translator that keeps formulas, charts, table of contents and annotations and makes bilingual copies. Runs as a command line tool, web UI, Windows EXE or Docker image. Works with Google, DeepL, Ollama and OpenAI, among others.

[Repository](https://github.com/PDFMathTranslate-next/PDFMathTranslate-next) · Python · license: AGPL-3.0 · last change 2026-11-07

## Known problems and fixes

- **Local Ollama model fails with "Error code: 502" / "ResponseError: (status code: 502)" in pdf2zh_next 2.0.10** Use the built-in Ollama service and leave /v1 off the host: pdf2zh_next file.pdf --ollama --ollama-model "glm4:9b" --ollama-host "http://192.168.0.2:11434". Dropping /v1 fixed it for the reporter. ([issue 41](https://github.com/PDFMathTranslate-next/PDFMathTranslate-next/issues/41))
- **Docker ignores OPENAILIKED_* variables; GUI says "OpenAI API key is required"** Those are 1.x names. In 2.x take the CLI option, replace -- with PDF2ZH_ and - with _. Working set: PDF2ZH_OPENAI_BASE_URL, PDF2ZH_OPENAI_API_KEY, PDF2ZH_OPENAI_MODEL. PDF2ZH_OPENAI=true without a valid key setting stops startup with the same error. ([issue 53](https://github.com/PDFMathTranslate-next/PDFMathTranslate-next/issues/53))
- **A non-scanned PDF is not translated at all while others work (2.8.1, BabelDOC 0.5.22)** Text in a font named F4 was taken for formulas. Fix given in the thread: comment out the "font_id in formula_font_ids" check in BabelDOC styles_and_formulas.py. To find such fonts, run with --debug and analyse the dump with babeldoc/tools/italic_assistance.py. ([issue 298](https://github.com/PDFMathTranslate-next/PDFMathTranslate-next/issues/298))
- **LM Studio through the custom OpenAI service gives "openai.APIConnectionError: Connection error" (2.8.2)** The cause was a bad timeout value; it worked once that was corrected. For LM Studio, issue 247 recommends the OpenAICompatible service. In issue 299 a reply says any text works as the API key for a local model, but the user there still could not connect. ([issue 329](https://github.com/PDFMathTranslate-next/PDFMathTranslate-next/issues/329))
- **Command line mode does not translate; debug log shows gui=True although it was not requested (2.6.4, Windows)** Check ~/.config/pdf2zh/config.v3.toml, which is loaded by default, and set gui = false under [basic]. An early version may have written true there. Suggested by the maintainers, not confirmed. ([issue 234](https://github.com/PDFMathTranslate-next/PDFMathTranslate-next/issues/234))
- **"Unable to export paragraphs that have not yet been formatted" with qwen-turbo (2.6.3, BabelDOC 0.5.9)** The model returned text far longer than the original, so it cannot fit the box at any scale. A reply blames model ability and advises qwen-plus-latest; the reporter still got the error with qwen-plus. A test run by another person through SiliconFlow was fine. No confirmed fix. ([issue 219](https://github.com/PDFMathTranslate-next/PDFMathTranslate-next/issues/219))
- **Glossary CSV terms (--glossaries test.csv) are applied only in some places or not at all (2.3.3, Qwen2.5 32B)** Glossary use depends on the model. The log showed the auto-extracted glossary holding longer phrases with a conflicting translation. Maintainers advise retesting with deepseek-v3; suggested, not confirmed. Another user saw the same with qwen-plus-latest. ([issue 105](https://github.com/PDFMathTranslate-next/PDFMathTranslate-next/issues/105))
- **qwen-mt-turbo leaves prompt text inside the translated PDF (2.3.4, BabelDOC 0.4.15)** qwen-mt is not properly supported; the same options with DeepSeek worked. Issue 235 adds that translation-only models generally lose automatic term extraction, glossaries and cross-column or cross-page consistency, so use a general LLM. ([issue 132](https://github.com/PDFMathTranslate-next/PDFMathTranslate-next/issues/132))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
