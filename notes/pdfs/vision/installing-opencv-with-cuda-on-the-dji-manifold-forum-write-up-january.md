# Installing OpenCV with CUDA on the DJI Manifold: forum write-up, January 2016

<!-- source: https://bbs.robomaster.com/article/2095 -->
<!-- section: vision/deployment -->
<!-- about: Steps and pitfalls for building OpenCV 2.4.10 with CUDA 6.5 on DJI's original Manifold computer, from a 2016 forum post. -->

A forum user's account of getting CUDA 6.5 and OpenCV running on DJI's original ARM-based Manifold onboard computer, dated 2016-01-27. The software versions are long outdated, so it only helps teams reviving that old hardware.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/201601/27/110413mnnnzginmnc7lmgg.attach/%E7%A7%92%E7%AE%97%E4%B8%8B%E5%AE%89%E8%A3%85opencv%E6%80%BB%E7%BB%93.pdf) · [Forum post](https://bbs.robomaster.com/article/2095) · 5 pages · 2016

## Key points

- Working combination: CUDA toolkit 6.5 from the L4T r21.3 armhf package, plus OpenCV 2.4.10 compiled from source on the Manifold. The author reports that the build, tests and a camera check all passed.
- Avoid OpenCV 2.4.9 with CUDA 6.5. The author's build failed at 78%, and a foreign website pointed to a bug in that pairing that 2.4.10 fixes.
- The supplied libopencv4tegra 2.4.10.1 package was not enough for development: the author found libraries but no header files. The guide still installs it as a precaution, without testing whether it can be skipped.
- The first CUDA install failed because the apt package update failed. It took four days to trace this to the campus network; the same update worked on an outside connection. GTK 2.0 download failures had the same cause.
- Swapping in other Chinese package mirrors did not help, because the ones the author tried carried no ARM packages for the Manifold's Ubuntu.
- Install the build dependencies before compiling: cmake, libav, Video4Linux, Eigen3, GLEW and GTK 2.0 development packages. A longer fallback package list is given in case the build still fails.
- Key CMake settings: WITH_CUDA=ON, CUDA_ARCH_BIN="3.2", CUDA_ARCH_PTX empty, and both BUILD_TESTS and BUILD_PERF_TESTS off. Then build and install with make -j4.
- To check the install, the author builds the OpenCV template project in Code::Blocks. It fails to link until the OpenCV libraries, usually in /usr/local/lib, are added in the linker settings.

## Where to look

| Pages | Topic |
|---|---|
| 1 | What went wrong: network, missing headers, 2.4.9 bug |
| 1-2 | CUDA 6.5 install commands |
| 2 | Supplied OpenCV package install |
| 2-3 | Dependency packages and fallback list |
| 3-4 | Getting OpenCV 2.4.10 and making the build folder |
| 4 | CMake options and compile command |
| 4-5 | Testing the install with Code::Blocks |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
