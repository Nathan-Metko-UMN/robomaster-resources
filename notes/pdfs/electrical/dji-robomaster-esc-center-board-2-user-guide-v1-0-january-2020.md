# DJI RoboMaster ESC Center Board 2 user guide (v1.0, January 2020)

<!-- source: https://bbs.robomaster.com/wiki/20204847/811048 -->
<!-- section: electrical/power -->
<!-- about: Official DJI manual for the ESC Center Board 2: port ratings, CAN pin order, mounting dimensions and specifications, with an English section. -->

DJI's official manual for the ESC Center Board 2, a small board that splits one 24 V input into seven outputs and joins eight CAN ports. It dates from January 2020 and already includes a full English section, so no translation is needed.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/039e23c3c0b44517b57c1c8215d5c5ea1760860864221/RoboMaster%20%20%E7%94%B5%E8%B0%83%E4%B8%AD%E5%BF%83%E6%9D%BF2%20%E4%BD%BF%E7%94%A8%E8%AF%B4%E6%98%8E.pdf) · [Forum post](https://bbs.robomaster.com/wiki/20204847/811048) · 18 pages · DJI RoboMaster · 2020

## Key points

- Power input is one XT60 port at 24 V, rated 30 A with a 60 A peak.
- Seven XT30 outputs sit in parallel, each rated 15 A with a 30 A peak. All seven share the single input, so their combined draw is bound by its 30 A rating, not by 7 x 15 A.
- Eight CAN ports are all wired in parallel: three 2-pin ports on each of two sides, plus one 2-pin and one 4-pin port on top. The board therefore extends one CAN bus; it does not give separate buses.
- The 4-pin CAN port carries CANL, CANH, an unconnected pin and GND. Check the pin-order drawings before making cables, since the manual warns that wrong wiring can badly damage the cables or the board.
- The board measures 41 x 41 x 14 mm and weighs 28 g. The mounting drawing also gives a 36 mm dimension in both directions and four-place callouts of 2.7 and 5.0 mm.
- Rated operating temperature is 0 to 55 C.
- Leave the silicone case closed and put the rubber plug in unused power ports. Both steps keep debris from shorting the board.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | English: disclaimer, warnings and introduction |
| 3-5 | English: port layout, current ratings and CAN pin order |
| 6 | English: mounting dimensions |
| 7 | English: specifications |
| 8-12 | Chinese version |
| 12-17 | Japanese version |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
