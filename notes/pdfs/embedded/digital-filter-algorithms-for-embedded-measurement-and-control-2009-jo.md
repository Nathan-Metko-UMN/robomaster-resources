# Digital filter algorithms for embedded measurement and control (2009 journal article, repost)

<!-- source: https://bbs.robomaster.com/article/311 -->
<!-- section: embedded/tutorials -->
<!-- about: Four-page 2009 article on seven simple ADC filters (limit, median, four averages, low-pass) with short C examples and advice on when to use each. -->

A short 2009 article from a Chinese electronics journal, by authors at Huai'an College of Information Technology, reposted in 2015. It explains seven simple software filters for ADC samples, with short C examples. It is general microcontroller material, not about a RoboMaster robot.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201503/16/172912v72a13gkraa7wwu2.attach/%E5%B5%8C%E5%85%A5%E5%BC%8F%E6%B5%8B%E6%8E%A7%E7%B3%BB%E7%BB%9F%E4%B8%AD%E6%95%B0%E5%AD%97%E6%BB%A4%E6%B3%A2%E7%AE%97%E6%B3%95%E7%9A%84%E5%AE%9E%E7%8E%B0.pdf) · [Forum post](https://bbs.robomaster.com/article/311) · 4 pages

## Key points

- Limit filter: reject a sample that differs from the last valid one by more than a set threshold, and keep the old value. Suits slow signals such as temperature, humidity or liquid level. The threshold comes from experience or a test; the example uses 10 counts.
- Median filter: take an odd number of samples (11 in the example), sort them and use the middle one. Good for slow signals; the authors advise against it for fast-changing ones.
- Plain average: suits random noise around a steady mean. More samples give a smoother but less responsive result. Choosing 4, 8 or 16 samples lets a bit shift replace the division.
- Trimmed average: drop the highest and lowest samples before averaging, so a single spike does not pull the result. Use 4, 6, 10 or 18 samples so that the divisor stays a power of two.
- Weighted average: newer samples count more, so the output follows trends better. The example uses 8 samples with integer weights rising from 18 to 46 that add up to 256.
- Moving average: takes one new sample per call and averages it with stored past ones (12 in the example) in a ring buffer. It costs RAM but fits slow ADCs or fast signals, where sampling a full batch each time would take too long.
- First-order low-pass: output = a x new sample + (1 - a) x previous output, a software version of an RC filter. The text wants a much smaller than 1; the example uses 0.25. Noise above half the sampling rate still needs a hardware filter.
- Our check: do not paste the code as is. The weighted example stores 256 in a char, which overflows on 8-bit types. The limit and low-pass functions do not save the previous value themselves, so your calling code must store the returned result. The scanned text also garbles some code.
- To choose a filter, the authors first check memory, compute time and real-time needs, then match the filter to the main noise source and the signal. The article has no measured results or test plots.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Why filter ADC samples; limit filter; start of median filter |
| 2 | Rest of median filter; plain, trimmed and weighted averages |
| 3 | Moving average, low-pass filter, Table 1 comparing the methods |
| 4 | Bottom of page: how to choose a filter, references. The rest is an unrelated e-payment article |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
