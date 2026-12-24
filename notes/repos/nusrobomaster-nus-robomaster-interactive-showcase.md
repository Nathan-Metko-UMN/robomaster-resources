# NUS website frontend for driving RoboMaster robots remotely over WebRTC

<!-- source: https://github.com/nusrobomaster/NUS_RoboMaster_Interactive_Showcase -->
<!-- section: s1-ep/projects -->
<!-- about: Known problems and fixes from the issue threads of nusrobomaster/NUS_RoboMaster_Interactive_Showcase. -->

React frontend where users log in with a nickname, queue for a free robot and drive it from home over WebRTC. This repo is only the website: the signalling server and the RoboMaster S1 robot control code are in two separate linked repos.

[Repository](https://github.com/nusrobomaster/NUS_RoboMaster_Interactive_Showcase) · CSS · Calibur Robotics (National University of Singapore) · license: not stated · last change 2022-02-21

## Known problems and fixes

- **Can several viewers watch one robot's video stream over WebRTC?** Not as built: the signalling server sets up one user and one stream at a time. robot.py in the S1 Web Remote repository would probably need several RTCPeerConnection objects. Suggested, not confirmed: use https://github.com/DouglasMacKrell/DougTV (WebRTC + Socket.io) as a guide. ([issue 11](https://github.com/nusrobomaster/NUS_RoboMaster_Interactive_Showcase/issues/11))

*Written and checked by AI from the README, the file list and the issue threads, December 2026. The code was not run.*
