# Getting files from Chinese sites

[Home](../README.md) › [Guides](README.md)

**In short:** Start with RMSearch, which lets you search the RoboMaster forum in English<sup>[1](https://github.com/gavinhiggins/rmsearch)</sup>. Most of the work after that is getting files from Baidu Pan, a Chinese cloud drive where teams share large files behind a short code, such as `HW26` for Hello World (Zhejiang)<sup>[2](https://bbs.robomaster.com/article/1937989)</sup>. Set up one forum login and one Baidu login for the team, and translate the report before you open the CAD. Try old links too: a check of old forum posts found only about 15% of Baidu links dead<sup>[3](https://neomelt.github.io/rm-forum-atlas/)</sup>.

## Get a release in seven steps

1. **Test your accounts first.** Forum posts open without an account, but some downloads may ask for a DJI login. Baidu Pan, Bilibili and WeChat usually want a Chinese phone number.
2. **Search by season.** Mainland teams tag 2027 releases for RMUC (the main contest) with RM2027, school and team name<sup>[6](https://bbs.robomaster.com/article/1969149)</sup>.
3. **Read the whole post for codes.** RMSearch copies Baidu codes in one click<sup>[1](https://github.com/gavinhiggins/rmsearch)</sup>. Magician (ShanghaiTech) sends its hardware file password on QQ, a chat app, after you give your school and team<sup>[7](https://bbs.robomaster.com/article/1883967)</sup>.
4. **Save the files to your own Baidu Pan, then download.** BaiduPCS-Go, a command-line tool, does both and resumes broken downloads, but is no faster than the official app<sup>[8](https://github.com/qjfoidnh/BaiduPCS-Go)</sup>.
5. **Log in to that tool with browser cookies.** Copy them from the Baidu Pan home page and run `BaiduPCS-Go login -cookies=<Cookies>`<sup>[8](https://github.com/qjfoidnh/BaiduPCS-Go)</sup>. Keep them private, because they give access to the account.
6. **Read the report, then the CAD, then try building it**<sup>[9](../translations/mechanical/design-skills/smbu-polar-bear-experience-notes-2025/smbu-polar-bear-experience-notes-2025.pdf)</sup>.
7. **Check the use terms.** Organizers advise teams to ban commercial use without permission and ask for credit<sup>[10](https://bbs.robomaster.com/article/4820)</sup>.

## Translate what you downloaded

| Material | Tool | How to use it |
|---|---|---|
| PDF report | pdf2zh (needs Python 3.11 or 3.12)<sup>[11](https://github.com/PDFMathTranslate/PDFMathTranslate)</sup> | `pdf2zh report.pdf -li zh -lo en` writes an English PDF and a bilingual one<sup>[11](https://github.com/PDFMathTranslate/PDFMathTranslate)</sup> |
| Scanned PDF | `pdf2zh[ocr]` | Experimental; may misread handwriting and equations<sup>[11](https://github.com/PDFMathTranslate/PDFMathTranslate)</sup> |
| Bilibili video | VideoCaptioner | Downloads, transcribes and translates; free options need no key<sup>[12](https://github.com/WEIFENG2333/VideoCaptioner)</sup> |
| Video, on your own GPU | Whisper medium with `--task translate` | Needs about 5 GB of GPU memory; the default model does not translate<sup>[13](https://github.com/openai/whisper)</sup> |
| Code comments | Comment Translate (VS Code) | Hover to translate; switch to Bing if Google fails<sup>[14](https://github.com/intellism/vscode-comment-translate)</sup> |

Literal translations can mislead: the "energy mechanism" is officially the Power Rune<sup>[15](https://github.com/CompPsyUnion/translate-skill)</sup>. The translate-skill glossary lists such terms in a CSV file<sup>[15](https://github.com/CompPsyUnion/translate-skill)</sup>.

## Which site to use for what

| Site | Use it for | Know before you go |
|---|---|---|
| RMSearch | Forum posts, filtered by season, school or file type<sup>[1](https://github.com/gavinhiggins/rmsearch)</sup> | Adds new posts weekly<sup>[1](https://github.com/gavinhiggins/rmsearch)</sup> |
| RM Search (search.scutbot.cn) | Text inside PDFs, official notices<sup>[4](https://github.com/scutrobotlab/rm-search)</sup> | A different tool; try Chinese keywords too<sup>[16](https://bbs.robomaster.com/article/810113)</sup> |
| Forum (bbs.robomaster.com) | Original release posts<sup>[17](https://bbs.robomaster.com/article/16546)</sup> | Reviewed posts can appear late with older dates<sup>[18](https://github.com/asterShining/astrbot_plugin_Robomaster_Information)</sup> |
| SUT-DTS archive (GitHub) | Official rules, manuals and CAD, 2024 to 2027 | In Chinese and English<sup>[19](https://github.com/SUT-DTS/DJI-database)</sup> |
| Gitee (Chinese code host) | Team code | Look for a newer GitHub copy; RoboWalker (USTC) moved in 2023<sup>[20](https://bbs.robomaster.com/wiki/4574/18267)</sup> |
| Bilibili (video site) | Training and tuning videos<sup>[21](https://bbs.robomaster.com/article/814729) [16](https://bbs.robomaster.com/article/810113)</sup> | A Chrome extension puts basic menus in English<sup>[22](https://github.com/XilkyTofu/bilibili_translate_chrome_extension)</sup> |
| QQ, WeChat (chat apps) | Questions, some short notices<sup>[23](https://bbs.robomaster.com/article/54254) [24](https://bbs.robomaster.com/wiki/103459077/2114356)</sup> | WeChat QR codes expire, so ask for an invite<sup>[25](https://bbs.robomaster.com/article/54979)</sup> |

## Fix common problems

- **CAD will not open:** use SolidWorks 2024 or later for recent Hello World and ENTERPRIZE (HKUST) files, or open the STEP copy, a format most CAD programs read<sup>[2](https://bbs.robomaster.com/article/1937989) [26](https://bbs.robomaster.com/article/764738)</sup>.
- **Part names are garbled:** in SolidWorks, open System Options, Import, and untick 3D Interconnect<sup>[27](https://bbs.robomaster.com/wiki/4571/9477)</sup>.
- **The attachment is tiny:** in 2015-2016 posts it often holds only a text file with the Baidu link and code<sup>[3](https://neomelt.github.io/rm-forum-atlas/)</sup>.
- **A script says a Baidu link is dead:** scripts get this answer even for live links, so check in a browser<sup>[3](https://neomelt.github.io/rm-forum-atlas/)</sup>.
- **Nobody answers in a group:** search first, then open with the target and the fault, not "help, urgent"<sup>[28](https://bbs.robomaster.com/article/810096)</sup>.
- **Rule links look old:** the English section still linked the 2026 Q&A when the Chinese one had 2027<sup>[29](https://bbs.robomaster.com/wiki/20204847/811012)</sup>. Always check the current manual.

Check the forum each August and September, when new releases follow the national finals<sup>[3](https://neomelt.github.io/rm-forum-atlas/)</sup>.

## Read next

- **[RMSearch: search the RoboMaster forum in English, with a 120-term dictionary](https://github.com/gavinhiggins/rmsearch)** `EN`: Start here: English forum search with filters for CAD, PDFs and Baidu links, plus an editable Chinese query.
- **[BaiduPCS-Go: command-line client for Baidu Pan](https://github.com/qjfoidnh/BaiduPCS-Go)**: Commands for Baidu Pan login, saving shared files and downloading whole folders.
- **[PDFMathTranslate (pdf2zh): PDF translation with a GUI and no key needed](https://github.com/PDFMathTranslate/PDFMathTranslate)** `EN`: Install steps, options and OCR for translating Chinese PDF reports.
- **[SUT-DTS archive of official RoboMaster documents, 2024 to 2027, both languages](https://github.com/SUT-DTS/DJI-database)**: Official rules, protocols, manuals and CAD for 2024 to 2027 in Chinese and English.
- **[VideoCaptioner: transcribe and translate video subtitles](https://github.com/WEIFENG2333/VideoCaptioner)**: Commands to download, transcribe and translate Bilibili videos without an API key.
- **[Translation skill for AI agents with a RoboMaster term glossary (CSV)](https://github.com/CompPsyUnion/translate-skill)**: RoboMaster term glossary in CSV for consistent official English names.

<details><summary>Sources (29)</summary>

1. [RMSearch: search the RoboMaster forum in English, with a 120-term dictionary](https://github.com/gavinhiggins/rmsearch), 2026
2. [RM2026 infantry gimbal: SolidWorks source and design report](https://bbs.robomaster.com/article/1937989), Hello World (Zhejiang University), 2026
3. [RM Forum Atlas: index and statistics of all public RoboMaster forum posts](https://neomelt.github.io/rm-forum-atlas/)
4. [RM Search: search engine for RoboMaster forum posts, notices and PDFs](https://github.com/scutrobotlab/rm-search), South China Tiger (South China University of Technology), 2025
5. [robomaster-monitor: Feishu (Lark) alerts for new RoboMaster forum posts](https://github.com/Aurora-UJS/robomaster-monitor), Aurora (Jiangsu University), 2026
6. [RMUC 2027 Participant Manual V1.1.0 (December 2026)](https://bbs.robomaster.com/article/1969149), 2026
7. [Compact AX650 computer for auto-aim (carrier board design)](https://bbs.robomaster.com/article/1883967), Magician (ShanghaiTech University), 2026
8. [BaiduPCS-Go: command-line client for Baidu Pan](https://github.com/qjfoidnh/BaiduPCS-Go), 2026
9. [Little Penguin's Experience Notes v1.2.0, Shenzhen MSU-BIT Polar Bear Team (2025)](../translations/mechanical/design-skills/smbu-polar-bear-experience-notes-2025/smbu-polar-bear-experience-notes-2025.pdf), Polar bear, 2025
10. [Organizer advice on protecting teams' open-source designs and code](https://bbs.robomaster.com/article/4820), 2018
11. [PDFMathTranslate (pdf2zh): PDF translation with a GUI and no key needed](https://github.com/PDFMathTranslate/PDFMathTranslate), 2026
12. [VideoCaptioner: transcribe and translate video subtitles](https://github.com/WEIFENG2333/VideoCaptioner), 2026
13. [Whisper: offline speech recognition that translates Chinese audio to English](https://github.com/openai/whisper), 2026
14. [Comment Translate: read Chinese code comments in VS Code](https://github.com/intellism/vscode-comment-translate), 2026
15. [Translation skill for AI agents with a RoboMaster term glossary (CSV)](https://github.com/CompPsyUnion/translate-skill), Computer Psycho Union (University of Nottingham Ningbo China), 2027
16. [How to find and check RoboMaster information online: a beginner guide](https://bbs.robomaster.com/article/810113), 2025
17. [Overview of official RoboMaster channels and where to ask questions](https://bbs.robomaster.com/article/16546), 2024
18. [AstrBot plugin that sends RoboMaster forum posts to QQ with AI summaries](https://github.com/asterShining/astrbot_plugin_Robomaster_Information), 2026
19. [SUT-DTS archive of official RoboMaster documents, 2024 to 2027, both languages](https://github.com/SUT-DTS/DJI-database), SUT-DTS, 2027
20. [STM32 control course: motors, chassis power, gimbal, shooter and referee link](https://bbs.robomaster.com/wiki/4574/18267), RoboWalker (University of Science and Technology of China), 2027
21. [SuperPower 2026 season new-member training videos and slides](https://bbs.robomaster.com/article/814729), SuperPower (Tongji University), 2026
22. [Extension that puts Bilibili's menus in English](https://github.com/XilkyTofu/bilibili_translate_chrome_extension), 2024
23. [HKUST ENTERPRIZE open-source index and QQ group 581184202](https://bbs.robomaster.com/article/54254), ENTERPRIZE (HKUST), 2024
24. [Where to ask the RoboMaster organizers and find official notices](https://bbs.robomaster.com/wiki/103459077/2114356), RoboMaster Organizing Committee, 2027
25. [Directory of RoboMaster QQ, WeChat and Discord groups](https://bbs.robomaster.com/article/54979), 2023
26. [RM2025 serial-leg wheel-legged infantry: full CAD and design report (HKUST)](https://bbs.robomaster.com/article/764738), ENTERPRIZE (Hong Kong University of Science and Technology), 2025
27. [RM2023 engineer robot with six-axis (6R) arm](https://bbs.robomaster.com/wiki/4571/9477), Hello World (Zhejiang University), 2023
28. [How to ask good technical questions, RoboMaster edition](https://bbs.robomaster.com/article/810096), 2025
29. [How to read the rulebooks: version numbers, Q&A status and what gets translated](https://bbs.robomaster.com/wiki/20204847/811012), 2027

</details>

<sub>Written from 213 collected facts and checked against the original texts in December 2026. Rules change every season, so check the current manual.</sub>
