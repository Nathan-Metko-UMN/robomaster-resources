# Dart aerodynamics: RANS CFD setup and analysis method, Beijing Institute of Technology, 2021-2023

<!-- source: https://bbs.robomaster.com/article/9337 -->
<!-- section: mechanical/dart -->
<!-- about: CFD recipe from Beijing Institute of Technology for simulating a RoboMaster dart at 25 m/s: turbulence model, mesh sizes, adaptive refinement, boundary conditions and vortex analysis. -->

Short method note by the Beijing Institute of Technology robot team on how it simulated airflow around its RoboMaster dart in the 2021-2023 seasons. It covers turbulence model, mesh, boundary conditions and vortex analysis. It is a CFD setup guide, not a dart design guide, and shows only one force plot.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/attachment/pre/v1/202305/23/204148rdumdczgnu3rxmn4.attach/%E9%A3%9E%E9%95%96RANS%E6%A8%A1%E5%9E%8B%E8%AE%BE%E7%BD%AE%E4%B8%8E%E5%88%86%E6%9E%90%E6%96%B9%E6%B3%95.pdf) · [Forum post](https://bbs.robomaster.com/article/9337) · 8 pages · Beijing Institute of Technology robot team · 2023

## Key points

- Turbulence model: the note argues for SST k-omega. It uses k-omega near the walls, where flow separates on curved surfaces, and k-epsilon in the far wake. Plain k-epsilon can suppress separation, and plain k-omega predicts the mid and far wake poorly.
- Flow domain: about 650 mm long and 220 mm high, with a 125 mm inlet section, a 225 x 130 mm core around the dart and a 300 mm wake zone. Only half the dart is solved, using its symmetry to save computing time.
- Mesh: polyhedral cells in four zones. Cell sizes are 1 to 0.1 mm in the core, 2 to 0.5 mm in the wake, 3 to 0.5 mm in the outer flow and 4 to 0.5 mm at the inlet.
- Adaptive mesh refinement runs only in the core and wake, every 5 time steps. The test is cell size divided by the Kolmogorov length (smallest eddy size): above 50 the cell is refined, below 5 cells are merged.
- Boundary conditions: 25 m/s velocity inlet at 300 K, pressure outlet at 0 static pressure and 300 K, and adiabatic walls. At this low speed, the team says either an ideal-gas or a real-gas model is good enough.
- Vortices are identified with the Omega-Liutex method because Q and lambda-2 results depend strongly on a hand-picked threshold. The useful threshold range is 0.51 to 0.60; the cited work found the largest vortex area at 0.51.
- Why vortices matter: a vortex core is a local pressure minimum, so vortices near the dart's surface make the pressure uneven. Periodic vortices therefore produce alternating forces on the dart in flight.
- The one result plot covers 25.2 to 33 ms of simulated time. Fy swings between about 0.13 and 0.18 N and Fz between about 0.05 and 0.07 N. The caption says lift and drag; the mesh axes suggest Fy is drag and Fz is lift.
- Missing: software name, cell count, time step, angle of attack, mesh-independence check and any comparison with flight or wind-tunnel tests. It also does not say if the plotted forces are for the half model, so treat them as indicative.

## Where to look

| Pages | Topic |
|---|---|
| 1-2 | Turbulence model comparison and gas model |
| 2-3 | Flow domain dimensions and mesh sizes by zone |
| 3-4 | Adaptive mesh refinement rule and example meshes |
| 4-5 | Boundary conditions |
| 5 | Vortex identification method and threshold |
| 6-7 | Vortex speed and pressure theory, lift and drag plot |
| 8 | References, mostly in English |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
