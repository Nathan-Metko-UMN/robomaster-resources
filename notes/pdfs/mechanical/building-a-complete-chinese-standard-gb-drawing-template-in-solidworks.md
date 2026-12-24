# Building a Complete Chinese-Standard (GB) Drawing Template in SolidWorks, Step by Step

<!-- source: https://bbs.robomaster.com/article/42406 -->
<!-- section: mechanical/design-skills -->
<!-- about: Screenshot tutorial for building GB-standard SolidWorks part, assembly, drawing and BOM templates, including A3/A4 sheets and Toolbox setup. -->

A 58-page screenshot tutorial on making SolidWorks part, assembly, drawing and BOM templates that follow the Chinese GB drafting standard. It is a general CAD guide with no RoboMaster content. The author is not named; the file is dated 2024-09-05.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/13722b896cf64eb78f30ca7afd7e4208/%E6%89%8B%E6%8A%8A%E6%89%8B%E6%95%99%E4%BD%A0%E5%88%9B%E5%BB%BA%E5%AE%8C%E6%95%B4%E7%9A%84SolidWorks%E5%9B%BD%E6%A0%87%E5%B7%A5%E7%A8%8B%E5%9B%BE%E6%A8%A1%E6%9D%BF.pdf) · [Forum post](https://bbs.robomaster.com/article/42406) · 58 pages

## Key points

- The author's reason for writing it: SolidWorks ships without a GB-compliant drawing template, and most online guides cover only part of the standard.
- It edits three default template files in order: part (.prtdot), assembly (.asmdot) and drawing (.drwdot). Hidden files must be made visible in Windows folder options first, or the templates may not show up.
- The edited part and assembly templates set the material to plain carbon steel and add an equation automatically. The author says to create test files and check that both appear. Teams using other materials would change that default.
- Sheet borders are sketched by hand in Edit Sheet Format: draw four lines, enter their coordinates, then give them a Fixed relation. The A3 sheet is built first, then A4, and each is saved as a reusable sheet format.
- The title block uses a linear pattern and Offset Entities to place its lines quickly. The dimensions are then hidden, not deleted. Only sample text entries are shown; readers fill in the rest.
- A Toolbox section makes the GB number and name of standard fasteners flow into the BOM by themselves. Back up the Toolbox "gb" folder before changing it.
- The BOM table is customized by column width, column properties and header text, then saved as bom-standard.sldbomtbt over the original in the SolidWorks chinese-simplified language folder. Back up the original first.
- An English install would likely use a different language folder, and US teams usually draw to ASME, not GB. The workflow carries over, but the GB sizes, font and title block mostly matter for drawings sent to Chinese shops.
- Most settings appear only in screenshots with little text, so a non-Chinese reader has to match dialog boxes by position. The Chinese drafting font it needs is offered separately by the author.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Purpose, font installation |
| 1-9 | Part template (.prtdot) |
| 10-15 | Assembly template (.asmdot) |
| 15-22 | Drawing template (.drwdot) and drafting standard settings |
| 23-26 | A3 sheet border |
| 27-30 | Title block lines and text |
| 30-37 | A4 sheet and saving sheet formats |
| 38-40 | Toolbox setup for standard parts |
| 41-44 | Test parts and assembly, names shown in the BOM |
| 45-56 | Drawing views and BOM table formatting |
| 57-58 | Installing the BOM template, final adjustments |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
