# TTCDist: distance from a moving single camera using time-to-contact

<!-- source: https://github.com/prgumd/TTCDist -->
<!-- section: s1-ep/projects -->
<!-- about: Known problems and fixes from the issue threads of prgumd/TTCDist. -->

Python code for a paper that estimates distance from one moving camera using time-to-contact. Runs on recorded data, a RealSense D435i live, or a DJI RoboMaster robot through the RoboMaster SDK. Test sequences are linked.

[Repository](https://github.com/prgumd/TTCDist) · Python · license: MIT · last change 2022-09-26

## Known problems and fixes

- **Does time-to-contact only work when the camera moves forward?** No. A reply says motion can be in any direction: equation 1 of the paper generalizes TTC to all 3 directions, and Theorems 3.1 and 3.2 give an equivalent constraint for each. ([issue 2](https://github.com/prgumd/TTCDist/issues/2))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
