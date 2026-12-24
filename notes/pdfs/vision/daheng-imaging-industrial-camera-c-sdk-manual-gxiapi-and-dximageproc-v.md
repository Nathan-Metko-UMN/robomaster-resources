# Daheng Imaging industrial camera C SDK manual (GxIAPI and DxImageProc), V2.0.4, 2019

<!-- source: https://github.com/cpeterz/notes -->
<!-- section: vision/camera-calibration -->
<!-- about: Vendor C API manual for Daheng industrial cameras: setup on Windows and Linux, capture modes, exposure, gain, triggers and image conversion. -->

Vendor programming manual from Daheng Imaging for its GenICam industrial cameras (USB2, USB3 and GigE), covering the C API on Windows and Linux. V2.0.4, dated 2019-02-21. It is not RoboMaster-specific; a copy sits in a personal notes repository. Newer SDK versions may differ.

[Chinese PDF](https://raw.githubusercontent.com/cpeterz/notes/master/C%E8%BD%AF%E4%BB%B6%E5%BC%80%E5%8F%91%E8%AF%B4%E6%98%8E%E4%B9%A6.pdf) · [Repo](https://github.com/cpeterz/notes) · 187 pages · Daheng Imaging (camera vendor)

## Key points

- Basic call order: GXInitLib, GXUpdateDeviceList, GXOpenDevice, configure and capture, GXCloseDevice, GXCloseLib. Cameras can be opened by index, serial number, IP, MAC or user ID; index numbering starts at 1.
- Three ways to get frames: a registered callback, GXGetImage polling, or the Linux-only zero-copy calls GXDQBuf/GXQBuf and GXDQAllBufs/GXQAllBufs. GXGetImage cannot be mixed with callback capture.
- For slow image processing on Linux, the manual suggests GXDQAllBufs, which returns all queued frames at once. The default is 5 capture buffers, so the receiving array needs at least 5 entries.
- After GXQBuf or GXStreamOff hands a buffer back, its pointer must not be touched. Start the capture thread after streaming starts and end it before streaming stops.
- Register the capture callback and set the buffer count before sending the start command; doing either afterwards returns GX_STATUS_INVALID_CALL.
- If processing falls behind, old frames stay in the library queue. GXFlushQueue empties it, which matters when aiming code needs the latest image.
- Exposure is set through GX_FLOAT_EXPOSURE_TIME and gain through GX_FLOAT_GAIN; query the allowed range first. USB2.0 cameras report gain as a raw register value, not dB. Auto modes accept limits and a region of interest.
- ROI is set by width, height and offsets, and offset plus size must stay within the current maximum, which binning or decimation can change. Frame rate has its own on/off mode, a target value and a measured value.
- An unplugged camera triggers only a notification through GXRegisterDeviceOfflineCallback. The program must close the device and handle reconnection itself.
- On GigE cameras, pausing in a debugger can trip the heartbeat timeout and drop the connection. The manual's example raises it to 300000 ms (5 minutes), in code or with the GIGE_HEARTBEAT_TIMEOUT environment variable.
- DxImageProc converts Bayer raw data to RGB24 (DxRaw8toRGB24) and offers white balance, contrast, gamma, sharpening, mirroring and defective pixel correction. Packed 10-bit and 12-bit data must be unpacked to Raw16 before defective pixel correction.

## Where to look

| Pages | Topic |
|---|---|
| 9-15 | Flowcharts: overall use, camera control, capture modes, offline and device events |
| 16-21 | Project setup: Visual Studio, Linux Makefile, Qt Creator |
| 22-29 | Quick start code: open, configure, capture, heartbeat setting |
| 32-40 | ROI, binning, decimation, pixel formats, test image, frame info |
| 41-51 | Acquisition modes, triggers, exposure, transfer control, frame rate |
| 52-59 | I/O pins, gain, black level, white balance |
| 60-66 | Payload size, GigE settings, bandwidth limit, lookup table, parameter sets, IP setup |
| 67-73 | Auto exposure and gain, pixel correction, ADC level, blanking |
| 74-77 | Command timeout and retries, stream statistics, packet resend, model-specific behavior |
| 78-88 | Types, error codes, enums and structs |
| 89-116 | Library, device and parameter read/write functions |
| 117-131 | Capture functions: buffers, zero-copy, callback, GXGetImage, flush |
| 131-141 | Offline and feature events, config file import/export, GigE IP functions |
| 142-180 | DxImageProc reference: format conversion and image adjustment |
| 181-186 | Color correction, contrast, gamma and sharpening parameters |
| 187 | Version history |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
