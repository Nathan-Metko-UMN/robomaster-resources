# Bambu Lab 3D Printing and Slicer Tuning Guide for a RoboMaster Lab, v1.2

<!-- source: https://bbs.robomaster.com/article/2257046 -->
<!-- section: mechanical/manufacturing -->
<!-- about: Practical guide to FDM printing robot parts on Bambu Lab printers: materials, calibration, slicer settings, strength rules and fixes for common print failures. -->

A lab's in-house guide to FDM printing on Bambu Lab printers with Bambu Studio, written by one self-taught member (team not stated). It has a beginner part, an advanced setting-by-setting part and a fault list. Values are personal experience, and a few settings are left blank.

[Chinese Word file](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/6713521e9cad46f181e50bd15c6824f91795149035794/%E6%95%99%E7%A8%8B%EF%BC%8B%E7%84%9A%E5%86%B31.2.docx) · [Forum post](https://bbs.robomaster.com/article/2257046)

## Key points

- Material choice: PLA for covers and lightly loaded parts (it absorbs moisture and turns brittle within about two years), PETG for higher loads and outer protection but not frames or extreme loads, TPU for suspension, wheels and seals, ABS for some load-bearing parts and spacers, only with ventilation.
- TPU: the author says the A1 cannot print it. On P and X series printers, feed it from an external spool, because the older AMS will clog.
- Setup order: level the bed, run machine calibration, dry the filament, calibrate it, then print a temperature tower, a full-plate first layer and test pieces. Tune model settings only after that.
- Dynamic flow calibration sets the K value (about 0.015-0.02 for PLA, 0.03-0.035 for PETG). Flow ratio is a separate filament setting. Calibrate each brand, test at least three colors, and save results under a new profile name.
- Strength: never load a part along its print direction; reorient it or offset it by about 45 degrees. Use 2 walls for light parts and 3-4 for loaded ones, triangle or grid infill, and 60% infill or more when strength is the priority.
- Slow settings the author reports as failure-free: 0.12 or 0.16 mm layers, 50 mm/s outer wall, 100 mm/s inner wall, fan at maximum, overhang setting off. General wall speed is 300-400 mm/s, or 150-250 mm/s for strong or odd-shaped parts, with a first layer near 100 mm/s.
- Holes print undersized. Set XY hole compensation to half the measured error, so a hole 0.5 mm too small gets +0.25 mm. The error depends on the material, so apply it per print and do not save it.
- Warping: add a brim of 3 mm on small parts or 5-7 mm on large ones, raise the bed 5-10 C, or use glue. Set the brim gap to 0-0.1 mm. For parts that keep falling over, such as a tensioner, the author suggests widening the brim from 3.5 mm to as much as 7 mm.
- Layer separation: cut print speed by a quarter to a third and halve wall and travel acceleration. Weak layer bonding: raise the nozzle 5-10 C and slow down slightly.
- Care: never hot-swap the SD card, since it can burn the card or electronics. Do not scrape the plate, because damaged coating ruins adhesion. Clean and regrease the lead screws every 2-3 months, or monthly under heavy use, and never wash them with water.

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
