# TimeChart: fast WebGL chart library for live robot data

<!-- source: https://github.com/huww98/TimeChart -->
<!-- section: tools/debugging -->
<!-- about: Known problems and fixes from the issue threads of huww98/TimeChart. -->

JavaScript library for plotting very large time series in the browser at 60 fps, with pan and zoom. The author built it for the SCUT team's web-based robot debugging tool. Live demo and benchmarks linked.

[Repository](https://github.com/huww98/TimeChart) · TypeScript · SouthChinaTiger (South China University of Technology) · 2020 · license: MIT · last change 2024-06-10 · **[Code tour](../code-tours/huww98-timechart.md)**

## Known problems and fixes

- **Lines do not appear when x is an absolute time such as Date.now() (e.g. 1626186924936).** Single-precision floats lose accuracy at large x. Set baseTime to the start time (baseTime: 1626186924936) and store x as small offsets (0, 257, 512). Large offsets can still jitter when zoomed far in (#60, #74); the owner suggests limiting zoom with minDomainExtent. ([issue 26](https://github.com/huww98/TimeChart/issues/26))
- **App gets sluggish as live data grows. How do you trim the oldest points?** Use 1.0.0-beta6 or later: call data.splice(0, 10) on the data array, then chart.update(). See the Dynamic data section of the README. The earlier wip-dynamic-data branch stopped drawing after about 131073 points, so use the release. ([issue 32](https://github.com/huww98/TimeChart/issues/32))
- **Zoom does nothing when TimeChart is loaded with an HTML script tag and given a plugins option.** Use new TimeChart.core(el, {...}) instead of new TimeChart(...) when passing plugins, with zoom: new TimeChart.plugins.TimeChartZoomPlugin({x: {autoRange: true}, y: {autoRange: true}}). Hold Ctrl and scroll to zoom. Confirmed. ([issue 39](https://github.com/huww98/TimeChart/issues/39))
- **Replacing chart.options.series at runtime duplicates the series.** Replacing the whole array does not work because its objects hold internal state. Add with chart.options.series.push(). Removing a series was not implemented; call chart.dispose() and build a new chart on the same element, which worked for the reporter. ([issue 61](https://github.com/huww98/TimeChart/issues/61))
- **Y auto range does not resume after stop, pan or zoom, and does not shrink after old data is removed.** Set chart.options.yRange = "auto" (confirmed); xRange works the same way. zoom.y.autoRange only sets the limits for interactive pan and zoom. Auto range only expands and never shrinks, by design. ([issue 84](https://github.com/huww98/TimeChart/issues/84))
- **"Uncaught TypeError: e is undefined" at plugins index.ts:94 after upgrading the 1.0.0 beta.** The built-in TimeChart.plugins.tooltip instance was removed from beta.9. Use tooltip: new TimeChart.plugins.TimeChartTooltipPlugin({enabled: true, xFormatter: ...}) instead. Confirmed. ([issue 58](https://github.com/huww98/TimeChart/issues/58))
- **X axis starts at 01:00 instead of 00:00 when plotting relative time (baseTime 0, performance.now()).** The axis reads x as a date in the client's time zone. Since v0.5.0 you can set xScaleType to d3.scaleLinear to show plain numbers, which was enough for the reporter. d3.scaleUtc can show 1970 ticks. Relative HH:MM:SS labels need your own D3 scale. ([issue 9](https://github.com/huww98/TimeChart/issues/9))
- **Old WebGL contexts pile up and slow the page when charts are reset by removing the parent div.** Keep the div, call chart.dispose(), then create a new TimeChart on the same div (fix in 0.5.1; a user confirmed this works). Do not call chart.update() on a disposed chart, or it raises an error. ([issue 12](https://github.com/huww98/TimeChart/issues/12))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
