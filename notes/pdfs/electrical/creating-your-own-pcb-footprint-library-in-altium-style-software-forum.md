# Creating your own PCB footprint library in Altium-style software (forum tutorial, 2015)

<!-- source: https://bbs.robomaster.com/article/1563 -->
<!-- section: electrical/design-skills -->
<!-- about: Beginner tutorial on making PCB footprints by hand or with the Component Wizard in an Altium-style library editor, with two worked examples. -->

A 9-page beginner tutorial from a December 2015 forum post, with no team named. It shows two ways to make a PCB footprint in an Altium-style PCB library editor: by hand and with the Component Wizard. The menu names date from 2015 or earlier, so newer software versions may differ.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/06/145914cx9ff4k7uekskp9i.attach/%E5%88%9B%E5%BB%BA%E8%87%AA%E5%B7%B1%E7%9A%84PCB%E5%85%83%E4%BB%B6%E5%B0%81%E8%A3%85%E5%BA%93.pdf) · [Forum post](https://bbs.robomaster.com/article/1563) · 9 pages

## Key points

- Both methods start with File > New > Library > PCB Library, which creates a blank library file holding one empty component. Save and rename it first. If the PCB Library panel is missing, open it with the PCB button at the lower right of the window.
- Manual example: an NPN transistor in imperial units. Pads are placed with Place > Pad, and pressing Tab opens the pad properties. The pads are b at (0,100), c at (-100,0) and e at (100,0).
- Pads must sit on a signal layer, while the part outline belongs on the Top Overlay (silkscreen) layer. The outline marks the board space the part takes up, so measure the real part before drawing it.
- Finish a manual footprint by setting its reference point under Edit > Set Reference: Pin, Center or Location.
- The author warns that hand-drawn footprints may have wrong dimensions, so check them against the manufacturer's datasheet before use.
- Wizard example: an Atmel ATF750C-10JC in an LCC package, made with Tools > Component Wizard. Settings are 100 x 25 mil rectangular pads, 10 mil outline width and 7 pins in each of the X and Y directions.
- In the wizard, check the datasheet for the unit (imperial or metric) and set the pad spacing to the part's real dimensions. The example puts pin 1 in the middle of the top row and numbers the pins counterclockwise.
- To collect the footprints from a finished layout, run Design > Make PCB Library in the PCB editor. It builds a library holding only the footprints in that design.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Creating and saving the library file, panel overview |
| 2-3 | Units, grids, layer colors, layer stack and preferences |
| 3-4 | Manual method: placing pads |
| 4-5 | Manual method: silkscreen outline and reference point |
| 5-9 | Component Wizard method, ATF750C-10JC example |
| 9 | Package type glossary and making a library from a board |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
