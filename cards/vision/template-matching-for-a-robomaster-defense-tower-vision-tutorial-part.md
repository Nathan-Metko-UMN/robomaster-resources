# Template matching for a RoboMaster defense tower, vision tutorial part 2 (NEFU, 2015)

<!-- source: https://bbs.robomaster.com/article/1469 -->
<!-- section: vision/tutorials -->
<!-- about: 2015 tutorial on using OpenCV template matching to keep tracking a target that has stopped moving, with a match threshold and a normalization pitfall. -->

Second post in a forum tutorial series on vision for an automatic defense tower, dated November 2015, from the undergraduate innovation lab at Northeast Forestry University. It uses OpenCV template matching. It is old: it predates current rules and today's armor-plate detectors.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201511/26/203930z3zgq2oidsbqoqtq.attach/%E6%A8%A1%E7%89%88%E5%8C%B9%E9%85%8D%E6%B3%95%E6%A3%80%E6%B5%8B%E5%9C%A8RM%E9%98%B2%E5%BE%A1%E5%A1%94%E7%9A%84%E5%BA%94%E7%94%A8.pdf) · [Forum post](https://bbs.robomaster.com/article/1469) · 8 pages · Northeast Forestry University

## Key points

- Problem solved: frame differencing (part 1 of the series) only sees moving targets. When the target stops, the difference image is just noise and tracking is lost.
- Approach: each time frame differencing succeeds, save the color image of the target as the newest template. When it fails, search the full frame for that saved template with OpenCV MatchTemplate.
- Speed: matching at full size is slow, so the 640x480 camera frame and the template are both halved in width and height first. The best-match position is then scaled back to original size.
- Result image: it must be single-channel 32-bit float, sized (W-w+1) x (H-h+1) for a W x H frame and w x h template.
- Reading the result: with the two squared-difference methods the minimum is the best match; with the correlation methods it is the maximum. The author says all six methods take similar time.
- Rejecting false matches: the author accepts a match only if the minimum is below 0.3; otherwise the target is flagged as lost.
- Pitfall: do not min-max normalize the result image, as the textbook example does. That forces a 0 into every result, so even an unrelated template appears to match perfectly.
- Admitted limits: the program is not yet stable and its parameters still need much tuning. Jitter reduction, mode switching and template updates during matching are left to the next part.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Why frame differencing fails on a stopped target |
| 2 | Program screenshot |
| 3 | MatchTemplate parameters and the six matching methods |
| 4 | Template update logic and image downscaling |
| 5 | Creating the result image and running the match |
| 6 | Finding the best point, 0.3 threshold, normalization pitfall |
| 7 | Match flag, known limits, plan for part 3 |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
