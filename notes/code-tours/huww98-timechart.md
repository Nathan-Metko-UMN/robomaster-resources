# Code tour: TimeChart: WebGL live time-series chart library, South China Tiger, season 2020

<!-- source: https://github.com/huww98/TimeChart -->
<!-- section: tools/debugging -->
<!-- about: TypeScript WebGL2 chart library for plotting large live time series in a browser, with pan, zoom, legend, tooltip and plugins; you supply the robot data link. -->

TypeScript library that draws large time series in a browser page with WebGL2, with pan, zoom, legend, crosshair and tooltip. It runs on a PC or tablet browser, not on a robot board, and has no robot communication code. It is a finished, npm-published library with a few unit tests.

[Repository](https://github.com/huww98/TimeChart) · SouthChinaTiger (South China University of Technology) · 2020 · license: MIT · commit `6d1d26c` of 2024-01-28 · [README notes](../repos/huww98-timechart.md)

## How it runs

1. `src/index.ts`: `new TimeChart(el, options)` adds the default plugins (`lineChart`, `d3Axis`, `crosshair`, `nearestPoint`, `legend`, `zoom`, `tooltip`) and calls the core class.
2. `src/core/index.ts`: `completeOptions` fills defaults; the constructor then builds `RenderModel`, attaches a shadow root, builds `CanvasLayer`, `SVGLayer`, `ContentBoxDetector` and `NearestPointModel`, and calls `apply` on each plugin.
3. `src/core/dataPointsBuffer.ts`: each series `data` array gets the `DataPointsBuffer` prototype. Its `push`, `pop`, `shift`, `unshift` and `splice` count points added or removed at each end since the last GPU sync.
4. Your page pushes `{x, y}` points and calls `chart.update()`. `demo/demo.js` does this every 5 ms with generated sine and cosine data, one point per ms per series.
5. `src/core/renderModel.ts`: `requestRedraw` merges calls into one `requestAnimationFrame`. `updateModel` then sets the x and y scale domains; with `realTime` on, the x window keeps its width and follows the newest point.
6. `src/core/renderModel.ts`: `update` dispatches `updated` to its listeners. `src/core/canvasLayer.ts` clears the canvas, and the axes, legend, tooltip and zoom limits refresh. Afterwards `_synced()` resets the counters.
7. `src/plugins/lineChart.ts`: `drawFrame` uploads only the changed points to `RG32F` textures, sets scale and offset in a uniform buffer, and draws each visible series with `drawArrays`. The vertex shader builds the line width.
8. `src/chartZoom/`: mouse drag, wheel and touch change the scale domains through `applyNewDomain`. `src/plugins/chartZoom.ts` then sets `xRange` and `yRange` to null, turns `realTime` off and calls `chart.update()`.
9. `src/core/nearestPoint.ts`: on mouse move, `domainSearch` finds the closest point by x in each visible series. `src/plugins/nearestPoint.ts` draws the markers; `src/plugins/tooltip.ts` shows the values if `tooltip.enabled` is true (default false).

## Read in this order

| File | What is there |
|---|---|
| [`README.md`](https://github.com/huww98/TimeChart/blob/6d1d26c70f03a71e321a27c9bb49d2896693910b/README.md) | Install, basic chart, plugin list, rules for changing live data, options |
| [`demo/demo.js`](https://github.com/huww98/TimeChart/blob/6d1d26c70f03a71e321a27c9bb49d2896693910b/demo/demo.js) | Best starting example: two live series, `baseTime`, `realTime`, zoom limits, tooltip, stop and follow buttons |
| [`src/options.ts`](https://github.com/huww98/TimeChart/blob/6d1d26c70f03a71e321a27c9bb49d2896693910b/src/options.ts) | All option types, the `LineType` enum (`Line`, `Step`, `NativeLine`, `NativePoint`), color conversion |
| [`src/index.ts`](https://github.com/huww98/TimeChart/blob/6d1d26c70f03a71e321a27c9bb49d2896693910b/src/index.ts) | Default `TimeChart` class with all standard plugins; `TimeChart.core` and `TimeChart.plugins` for script-tag users |
| [`src/core/index.ts`](https://github.com/huww98/TimeChart/blob/6d1d26c70f03a71e321a27c9bb49d2896693910b/src/core/index.ts) | Core class, default option values, plugin start-up, `update`, `onResize`, `dispose` |
| [`src/core/renderModel.ts`](https://github.com/huww98/TimeChart/blob/6d1d26c70f03a71e321a27c9bb49d2896693910b/src/core/renderModel.ts) | x and y scales, auto range, `realTime` window, redraw scheduling, `updated`/`resized`/`disposing` events |
| [`src/core/dataPointsBuffer.ts`](https://github.com/huww98/TimeChart/blob/6d1d26c70f03a71e321a27c9bb49d2896693910b/src/core/dataPointsBuffer.ts) | Array subclass that tracks changes not yet sent to the GPU |
| [`src/plugins/lineChart.ts`](https://github.com/huww98/TimeChart/blob/6d1d26c70f03a71e321a27c9bb49d2896693910b/src/plugins/lineChart.ts) | WebGL2 shaders, texture segments, incremental upload, drawing |
| [`src/plugins/webGLUtils.ts`](https://github.com/huww98/TimeChart/blob/6d1d26c70f03a71e321a27c9bb49d2896693910b/src/plugins/webGLUtils.ts) | Shader compile and program link helpers |
| [`src/chartZoom/`](https://github.com/huww98/TimeChart/tree/6d1d26c70f03a71e321a27c9bb49d2896693910b/src/chartZoom) | Pan and zoom for mouse, wheel and touch; independent of the chart core |
| [`src/plugins/`](https://github.com/huww98/TimeChart/tree/6d1d26c70f03a71e321a27c9bb49d2896693910b/src/plugins) | Axes, legend, crosshair, nearest point, tooltip, and the adapter that connects `ChartZoom` to the chart |
| [`src/plugins_extra/`](https://github.com/huww98/TimeChart/tree/6d1d26c70f03a71e321a27c9bb49d2896693910b/src/plugins_extra) | Optional `EventsPlugin` (labeled vertical lines) and `SelectZoomPlugin` (drag a box to zoom) |
| [`docs/authoring_plugins.md`](https://github.com/huww98/TimeChart/blob/6d1d26c70f03a71e321a27c9bb49d2896693910b/docs/authoring_plugins.md) | Guide to writing plugins, linked from the README; its text was not in the source read for this tour |
| test/ and test-d/ | Jest tests for the data buffer, search and zoom math, plus type tests; no rendering tests |
| [`benchmark/`](https://github.com/huww98/TimeChart/tree/6d1d26c70f03a71e321a27c9bb49d2896693910b/benchmark) | Pages comparing first paint and interaction with Chart.js and uPlot |

## To run it on your robot

- Data source: nothing here reads a robot. Write your own WebSocket, serial or ROS bridge code in the page, push `{x, y}` into each series `data` array, then call `chart.update()`. Copy the structure of `demo/demo.js`.
- Time base: x is in milliseconds relative to `baseTime` with the default time axis. Convert robot timestamps to ms, set `baseTime` to the session start, and keep x increasing within each series.
- Live window: set `realTime: true` and an initial `xRange`, for example `{ min: 0, max: 20 * 1000 }` for 20 s as in `demo/demo.js`. The width of that range becomes the scrolling window.
- Signals: list one entry per value in `series` with `name`, `color`, `lineWidth` and `lineType`. Use `LineType.Step` for states or setpoints; `stepLocation` (default 1) sets where the step occurs.
- Pan and zoom: pass `zoom: { x: {...}, y: {...} }`; an axis you leave out cannot be moved. The wheel pans x and Ctrl+wheel zooms x; add Alt to act on y. The demo uses `minDomainExtent` of 50 (ms) on x and 1 on y.
- Non-time x axis: the default `xScaleType` in `src/core/index.ts` is `scaleTime`. Pass another D3 scale factory such as `scaleLinear` if x is not a time in ms.
- Layout: give the chart element an explicit height. Default padding in `src/core/index.ts` is 10 px top and right, 45 px left, 20 px bottom; raise `paddingLeft` for long y labels.
- Offline use: the README script tags load D3 from jsDelivr and TimeChart from GitHub Pages. Install by npm or host the files locally if the debugging PC has no internet.

## Worth reusing

- `src/chartZoom/`: pan and zoom for any element with D3 linear scales. Needs `d3-scale` scales and `EventDispatcher` from `src/utils.ts`.
- `src/core/dataPointsBuffer.ts`: tracks additions and removals at both ends of an array for incremental upload. Only a type import, and it has unit tests.
- `domainSearch` in `src/utils.ts`: interpolating lower-bound search in sorted data, useful for timestamp lookup in logs. No dependencies, unit tested.
- `src/plugins_extra/events.ts`: marks named moments such as a shot or mode change on the time axis. Needs the chart core and `d3-selection`.
- `src/plugins_extra/selectZoom.ts`: box-select zoom with `enableX` and `enableY` switches. Needs the chart core.
- `src/plugins/webGLUtils.ts`: small shader compile and link wrapper with error text in debug mode. No dependencies.

## Watch out

- Old points are never dropped, so trim with `data.splice(0, n)`. Points already sent to the GPU cannot be edited, only deleted from the ends; never set `data.length` or assign by index. GPU textures come in 4 MiB blocks (256 x 2048 points) per series.
- With `realTime: true` and no `xRange`, the window keeps D3's default domain width of 1, which is 1 ms. Always give an initial range.
- Pan or zoom from the `zoom` plugin turns `realTime` off and sets both ranges to null, so y auto-scaling stops. Add a button that sets `realTime = true` and `yRange = 'auto'` on `chart.options`. `SelectZoomPlugin` leaves `realTime` on.
- Auto y range only grows: `updateModel` merges new values into the stored `yRange`, so one spike keeps the scale wide even after that point is deleted.
- WebGL2 is required; `getContext` throws without it. `forceWebGL1` remains in the defaults but nothing in the visible source reads it. Shader errors are only reported with `debugWebGL: true`.
- Only the window `resize` event triggers a resize. If a panel or tab changes the chart size, call `chart.onResize()` yourself.
- `makeContentBox` in `src/core/svgLayer.ts` sets the y offset from `paddingRight`, not `paddingTop`. The defaults are equal (10), so the crosshair box only shifts when you change one of them.
- Legend and tooltip rows are added for new series but never removed when a series leaves `options.series`. Set `visible: false` to turn off a signal, or rebuild the chart.

*Written and checked by AI from the source files, December 2026. The code was not run, and large repositories were read in part.*
