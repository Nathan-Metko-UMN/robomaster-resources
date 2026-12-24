# Diesel 2027: software architecture and interface documents, Foray (Zhaoqing University)

<!-- source: https://github.com/ZQU-Foray/foray_docs -->
<!-- section: autonomy/decision -->
<!-- about: Design documents for Foray's 2027 Diesel onboard software: architecture, repository split, naming and interface rules, and an armor light detection study; no code, migration unfinished. -->

Design documents for Diesel, team Foray's onboard computer software. They plan a ROS 2 stack for 3v3 University League (RMUL) matches, with a match simulator and RL-trained opponents, and set naming and interface rules. One study covers armor plate light detection. No code; migration to the target design is unfinished.

[Repository](https://github.com/ZQU-Foray/foray_docs) · Foray (Zhaoqing University) · 2027 · license: not stated · last change 2026-12-19

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/ZQU-Foray/foray_docs/blob/main/README.md) | Index of all documents with the status of each, and links to the team's code repositories |
| [`AGENTS.md`](https://github.com/ZQU-Foray/foray_docs/blob/main/AGENTS.md) | Entry point for contributors and AI agents: reading order, which document rules on which topic, status terms, hard rules, change checks |
| [`algorithm_structure.md`](https://github.com/ZQU-Foray/foray_docs/blob/main/algorithm_structure.md) | Target architecture: layers, parallel L6 and L5 safety, world model, candidate interfaces, offline development loop |
| [`repository_structure.md`](https://github.com/ZQU-Foray/foray_docs/blob/main/repository_structure.md) | Target split into repositories, criteria for splitting, dependencies, safety permissions, migration path and current status |
| [`interface_contract.md`](https://github.com/ZQU-Foray/foray_docs/blob/main/interface_contract.md) | Rules for shared interfaces: admission, versioning, breaking changes, retirement, request template and checklist |
| [`package_naming.md`](https://github.com/ZQU-Foray/foray_docs/blob/main/package_naming.md) | Package naming rule `diesel_<family>_<role>_<domain>`, with CMake, namespace and include path conventions |
| [`naming.md`](https://github.com/ZQU-Foray/foray_docs/blob/main/naming.md) | Rules for repository names, ROS nodes, topics, tf frames and code style, plus the old-to-new name mapping |
| [`dual_stream_disentanglement.md`](https://github.com/ZQU-Foray/foray_docs/blob/main/dual_stream_disentanglement.md) | Study on separating light bar color from armor plate pattern with an asymmetric two-stream network: training path and ablation plan |
| [`diesel_2027_traceability.md`](https://github.com/ZQU-Foray/foray_docs/blob/main/diesel_2027_traceability.md) | Matrix of decisions D01 to D22: evidence, where each is documented, execution status, conflicts with old rules, acceptance checks |
| [`diesel_naming_migration.md`](https://github.com/ZQU-Foray/foray_docs/blob/main/diesel_naming_migration.md) | Historical record of the P4 renaming of repositories, packages and C++ namespaces |

## Good to know

- This note is based on the README, the file list and the index entry. The other documents were not read, so their technical detail is not checked here.
- Documentation only: there is nothing to build or flash. The README gives no hardware list, ROS version or measured results.
- The README warns that items marked target, migration or candidate are not necessarily implemented. Check `diesel_2027_traceability.md` for the status of each decision.
- The code is in separate repositories under the ZQU-Foray organization. The README lists 11 for the onboard computer, including `diesel_interfaces`, `diesel_navigation`, `diesel_decision`, `diesel_vision_frontend` and `diesel_simulation`.
- Embedded control code is in the `ControllerCode` repository, for the MC02 (H723) board and the official DJI C board (F407).
- Three planned repositories do not exist yet: `diesel_autonomy` (to replace `diesel_decision`), `diesel_teleop` and `diesel_safety`.
- Repositories were renamed from `foray_*` to `diesel_*` on 2026-11-12. The four-part package names are mandatory for new packages, while existing packages change at their next breaking version.
- The two-stream light detection document is a research candidate and does not fix any interface.
- No license is stated, so ask the team before reusing text. The documents appear to be in Chinese, as the README is.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
