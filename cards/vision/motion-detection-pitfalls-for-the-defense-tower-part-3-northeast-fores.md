# Motion Detection Pitfalls for the Defense Tower, Part 3 (Northeast Forestry University, 2015)

<!-- source: https://bbs.robomaster.com/article/1531 -->
<!-- section: vision/tutorials -->
<!-- about: Short 2015 tutorial on making frame differencing and template matching work together for a fixed tower camera, with thresholds for false detections, shake and template updates. -->

Last of three forum tutorials (posted December 2015) by a Northeast Forestry University student on tracking enemy robots from a fixed defense tower camera. It covers combining three-frame differencing with template matching. Old: it targets an early-season defense tower and classical vision only.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/02/194512zc624q54opf704pf.attach/%E8%BF%90%E5%8A%A8%E6%A3%80%E6%B5%8B%E5%9C%A8RM%E9%98%B2%E5%BE%A1%E5%A1%94%E7%9A%84%E5%BA%94%E7%94%A8%E4%B8%AD%E8%8B%A5%E5%B9%B2%E5%B0%8F%E9%97%AE%E9%A2%98.pdf) · [Forum post](https://bbs.robomaster.com/article/1531) · 7 pages · Northeast Forestry University

## Key points

- Main failure of frame differencing: when a moving robot stops, its single connected region briefly breaks into many small ones, so the bounding box jumps to a random fragment.
- Fix: store the last target position and size. If either changes by more than a threshold in one frame, flag motion detection as failed and switch to template matching.
- Extra check: a robot looks roughly square in the image, so a box with a width-to-height ratio outside 0.67 to 1.5 is rejected as a false detection.
- Camera shake shows up as many large connected regions after the morphology step. The code counts rejected regions (tem_erase_num) and declares shake when the count is too high.
- After shake ends, a lone leftover region can look like an enemy. Frame differencing therefore stays off briefly and resumes on the 2nd frame after the shake (tem_Delay set to 1).
- A fixed template goes stale as the target moves, but updating it every frame makes the track drift. The author updates only when the match is getting worse yet still valid.
- Thresholds used: a match counts as successful when minValue is below 0.22 (lower is better), and the template is refreshed when minValue rises above 0.18.
- Main loop: if frame differencing succeeds, skip template matching; if it fails, run template matching. Then save the target data for the next frame.

## Where to look

| Pages | Topic |
|---|---|
| 2-3 | Region break-up when the target stops, with size, position and aspect ratio checks |
| 3-4 | Detecting camera shake and the delay before re-enabling |
| 5 | Template update rule and match thresholds |
| 6 | Switching between frame differencing and template matching |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
