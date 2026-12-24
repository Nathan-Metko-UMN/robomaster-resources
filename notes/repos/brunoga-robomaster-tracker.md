# Green ball tracker for RoboMaster robots in Go

<!-- source: https://github.com/brunoga/robomaster-tracker -->
<!-- section: s1-ep/projects -->
<!-- about: Known problems and fixes from the issue threads of brunoga/robomaster-tracker. -->

Small Go program that tracks a green ball with a RoboMaster robot, using GoCV (OpenCV bindings for Go). README is one line and does not say which robot models are supported.

[Repository](https://github.com/brunoga/robomaster-tracker) · Go · license: Apache-2.0 · last change 2024-08-06

## Known problems and fixes

- **Do I need to set DYLD_LIBRARY_PATH to the unitybridge bundle to run it on macOS from GoLand?** No. The owner says the variable is not needed: copy the library to ~/.unitybridge/ instead. ([issue 1](https://github.com/brunoga/robomaster-tracker/issues/1))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
