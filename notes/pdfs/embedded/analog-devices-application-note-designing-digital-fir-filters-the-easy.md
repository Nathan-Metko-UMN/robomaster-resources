# Analog Devices application note: designing digital FIR filters the easy way (Chinese edition)

<!-- source: https://bbs.robomaster.com/article/60 -->
<!-- section: embedded/tutorials -->
<!-- about: Analog Devices note on designing FIR low-pass filters: choosing tap count, window and Remez methods, fixed-point pitfalls and simulation, with a 27-tap example. -->

An 8-page Analog Devices application note on FIR filter design, partly adapted from a 1983 EDN article. It is general signal processing, not RoboMaster material. The theory still holds, but the chips and Fortran tools are from the 1980s. An English original probably exists, so search for that first.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201502/17/210153zma1ay6y1djcymm2.attach/%E8%BD%BB%E6%9D%BE%E8%AE%BE%E8%AE%A1%E6%95%B0%E5%AD%97FIR%E6%BB%A4%E6%B3%A2%E5%99%A8.pdf) · [Forum post](https://bbs.robomaster.com/article/60) · 8 pages · Analog Devices (chip vendor, not a RoboMaster team)

## Key points

- When to go digital: the note finds analog filters usually cheaper up to about 24 dB/octave of roll-off, and digital filters the better fit beyond 24 to 36 dB/octave.
- FIR versus IIR: FIR is always stable, can have linear phase and works with 12 to 16-bit coefficients. IIR usually needs 16 to 24 bits and careful stability design, but far fewer coefficients: 4 against 19 in a high-pass example.
- Specify a filter by tap count, passband edge, stopband edge and ripple ratio. Edges are divided by the sample rate, so they lie between 0 and 0.5; a 10 kHz edge sampled at 100 kHz becomes 0.1.
- Window method: with a Hamming window, taps are roughly 4 divided by the normalized transition width. A 0.2 to 0.3 transition gives 40, which the authors cut to 36 because the estimate usually runs 2 to 5 taps high.
- The Remez exchange method spreads ripple evenly and usually needs fewer taps than windowing. The authors say it gives a much more efficient filter in nearly 95% of designs.
- Worked low-pass example: 50 kHz sampling, 10 kHz passband edge, 14 kHz stopband edge, at most 0.2 dB ripple and at least 40 dB attenuation. The first estimate of 24 taps reached only 39.08 dB; 27 taps met the spec.
- Compute load is sample rate times taps. The example needs 1.35 million multiply-accumulates per second, or 740 ns each. Symmetric coefficients mean only 14 of the 27 values must be stored.
- Fixed-point advice: round coefficients to 16 bits, never truncate them. Estimate accumulator overflow from the sum of squared coefficients, then halve the coefficients until the check passes, or let the accumulator saturate.
- 16 bits may be too few for more than 67 dB of stopband attenuation or under 0.05 dB of passband ripple. In simulation, 16-bit and 32-bit versions nearly matched at 27 taps but differed clearly at 90 taps.
- Simulate before building: feed in cosine waves from 0 Hz to just under half the sample rate in normalized steps of 0.001, record the peak output at each, and limit the arithmetic to the target word size.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Digital versus analog filters, convolution basics |
| 2-3 | FIR, IIR and lattice filters compared |
| 3 | Design parameters, normalized frequency, trade-offs |
| 3-4 | Window method with a Hamming example |
| 4-5 | Remez exchange inputs and the 27-tap example |
| 5-6 | Hardware block diagram, memory and multiply-accumulate speed |
| 6-7 | Overflow handling, rounding errors, word size |
| 7-8 | Software simulation procedure |
| 8 | References and glossary of filter terms |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
