# Classic Filter Algorithms: 11 simple digital filters with C samples (forum repost, 2015)

<!-- source: https://bbs.robomaster.com/article/1761 -->
<!-- section: embedded/tutorials -->
<!-- about: Short generic comparison of 11 simple digital filters for sensor data, with pros, cons, window sizes and C samples that need fixing before use. -->

A 9-page generic cheat sheet, reposted in a forum thread dated December 2015, comparing 11 software filters for noisy sensor readings. Nine have short C samples for small microcontrollers; the two limiter combinations have none. No author or team is named, and nothing in it is specific to RoboMaster.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201512/22/191827tuxyw5kx065ku2yw.attach/%E7%BB%8F%E5%85%B8%E6%BB%A4%E6%B3%A2%E7%AE%97%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/1761) · 9 pages

## Key points

- Each filter gets a method, strengths and weaknesses. Covered: jump limiter, median, block average, moving average, trimmed mean, limiter plus moving average, first-order lag, weighted moving average, debounce, limiter plus debounce, and IIR.
- For isolated spikes, it favors the jump limiter (reject a sample that differs too much from the last one), the median of an odd number of samples, or the trimmed mean. The limiter does not stop periodic noise.
- For periodic noise, it favors the moving average or first-order lag. Both cost responsiveness: the moving average handles spikes poorly, and the lag filter adds phase delay that depends on its coefficient.
- Suggested window sizes are 12 samples for flow, 4 for pressure, 4-12 for liquid level and 1-4 for temperature; the trimmed mean uses 3-14. These are process-control values, so retune them for motor or IMU data.
- Debounce accepts a new value only after N differing samples in a row, which stops on/off chatter near a threshold. Its weakness is accepting a bad sample that lands on the last count, so the text suggests limiting first.
- IIR is presented as the flexible choice (low-, high-, band-pass or band-stop, designed in MATLAB) at the price of more computation. The sample is a fourth-order band-pass with fixed coefficients that uses chip-specific multiply registers.
- Do not paste the code. In the PDF text, several averaging loops overwrite the sum instead of adding to it, and the weighted average never applies its weight table.
- The first-order lag sample also disagrees with its own formula: the weights on the old and new values are swapped, and the result is not divided by the base of 100.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Limiter, median, block average, moving average, trimmed mean, limiter plus average |
| 2-4 | First-order lag, weighted average, debounce, limiter plus debounce, IIR formula |
| 5-6 | C samples: limiter, median, block average, moving average |
| 6-8 | C samples: trimmed mean, first-order lag, weighted average, debounce |
| 8-9 | C sample: fourth-order IIR band-pass |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
