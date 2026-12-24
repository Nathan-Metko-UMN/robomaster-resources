# Color-based visual tracking for soccer robots (Nanjing University of Technology paper, 2007)

<!-- source: https://bbs.robomaster.com/article/1158 -->
<!-- section: vision/prediction-ballistics -->
<!-- about: Short 2007 robot soccer paper on fast YUV color lookup, region growing and Kalman-guided search windows for tracking a ball. -->

A 3-page 2007 journal paper from Nanjing University of Technology on tracking a colored ball with YUV lookup tables and a Kalman filter. It was shared on the RoboMaster forum in 2015. It is about robot soccer, not RoboMaster, and is dated, but the ways it saves computation still make sense.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201510/25/104848xwkhwcwyuk3x03ax.attach/%E5%9F%BA%E4%BA%8E%E9%A2%9C%E8%89%B2%E7%9A%84%E8%B6%B3%E7%90%83%E6%9C%BA%E5%99%A8%E4%BA%BA%E8%A7%86%E8%A7%89%E8%B7%9F%E8%B8%AA%E7%AE%97%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/1158) · 3 pages · Nanjing University of Technology (academic authors, not a RoboMaster team)

## Key points

- Color space: the authors chose YUV. RGB values of one color scatter too much as conditions change, and converting to HSV costs too much computation for real-time use.
- Fast color test: three 256-entry byte tables (Y, U, V) hold one bit per color. Combining the three lookups with bitwise AND checks a pixel against up to 8 colors at once, instead of 6 threshold comparisons per color.
- Color tables are learned offline from images taken under different lighting and viewing angles. Their orange ball came out at about Y 30-255, U 47-120, V 160-255, with 128 added to U and V so they can index the table.
- Detection: scan the first frame until one pixel matches, then grow the region from that seed. Pixel count, coordinate sums and bounding box are updated along the way, so the center is just sum divided by count.
- Tracking: a linear Kalman filter with 2D position and velocity as its state predicts where the ball will be, so only a window around that point is searched, not the whole image.
- Window size and search step scale with the last bounding box: about 1.5 times its longer side for the window and 0.1 times its shorter side for the step. Both factors were tuned by experiment.
- Search order: check the predicted center first, then step outward along lines, starting with the one that fits the target's estimated acceleration. If every line fails, enlarge the window and add more lines.
- Reported result: position error within about 10 pixels for a fast ball, including when partly hidden. The paper gives no frame rate, timing or comparison with other methods, so its real-time claim is not backed by numbers.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Color space choice and threshold cost |
| 2 | Lookup tables, region growing, center calculation, Kalman equations |
| 3 | Motion model, search window and search order, results, references |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
