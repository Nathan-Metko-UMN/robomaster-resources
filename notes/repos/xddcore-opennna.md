# OpenNNA: neural network accelerator for Zynq-7020 FPGAs

<!-- source: https://github.com/xddcore/OpenNNA -->
<!-- section: vision/deployment -->
<!-- about: Known problems and fixes from the issue threads of xddcore/OpenNNA. -->

Undergraduate thesis project: HLS C++ operators, Vivado SDK code, a paper and a handwritten-digit demo. Armor plate detection is only named as a possible use. README links two fixes for an IP core bug that gives wrong results.

[Repository](https://github.com/xddcore/OpenNNA) · C++ · license: not stated · last change 2023-09-04

## Known problems and fixes

- **IP core re-synthesized from the released HLS source (Vitis HLS 2020.1) gives wrong recognition results** The author reports the bug fixed in the later project OpenNNA_HLS_Network230713.zip, under release tag HLS_Network_Fixup. Earlier HLS projects gave wrong results. The prebuilt process_element.20230523.zip (tag Bug_Fixup) worked for users. ([issue 2](https://github.com/xddcore/OpenNNA/issues/2))
- **Network demo on ZYNQ-7100 gives wrong output and low accuracy; disabling D-Cache does not help** Traced to the self-synthesized NNA IP core. Swapping in the prebuilt core from release tag Bug_Fixup restored good accuracy for a user. See issue 2 for the later source fix. ([issue 1](https://github.com/xddcore/OpenNNA/issues/1))
- **Nothing happens after flashing the design to the ZYNQ-7020 board** With sdk/local/main.c, watch the log on the serial port. With echo.c, the board is a TCP server: run sdk/tcpip/real_time_num.py (needs a camera) or tcp_test.py on a Windows or Linux PC. ([issue 3](https://github.com/xddcore/OpenNNA/issues/3))
- **Which IP address and port does the TCP demo use?** Set in sdk/tcpip/real_time_num.py near line 263: s.connect(('192.168.3.136',7)). The port is 7. The author thinks the board address comes from DHCP, so look it up on your router and edit it. Test images are in release tag Test_Dataset. ([issue 3](https://github.com/xddcore/OpenNNA/issues/3))
- **Which tool versions does OpenNNA need, and which board is recommended?** Vivado HLS 2020.1 and Vivado + SDK 2018.3 or 2019.1. Recommended board: ALIENTEK (Zhengdian Yuanzi) ZYNQ-7020, xc7z020clg400-2. Import the packaged projects from the README quick check section. There is no step by step tutorial. ([issue 3](https://github.com/xddcore/OpenNNA/issues/3))
- **Where is the HLS testbench?** There is none. The author debugged in plain C first, then added HLS pragmas and synthesized. The Visual Studio simulation project is in release tag PE_Network_Sim_VisualStudio. ([issue 1](https://github.com/xddcore/OpenNNA/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
