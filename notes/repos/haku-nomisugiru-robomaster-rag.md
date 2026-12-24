# RoboMaster CAD RAG: local search tool for 2,617 open-source RoboMaster CAD files

<!-- source: https://github.com/haku-nomisugiru/robomaster-RAG -->
<!-- section: mechanical/cad-parts -->
<!-- about: Local Windows search service that finds existing RoboMaster CAD among 2,617 files by function, part number, specs or reference model, and downloads the originals. -->

A local search service that finds existing RoboMaster CAD by function, part number, structured specs or a reference CAD model, so engineers and AI tools avoid remodeling parts. It holds 3,468 component cards covering 2,617 CAD file entries. The README names no team; the packaged release it links is v0.5.3.

[Repository](https://github.com/haku-nomisugiru/robomaster-RAG) · Python · license: MIT (code only; CAD terms vary by author) · last change 2026-11-15

## What you need

- Windows x64 for the packaged release
- About 6.24 GB of downloads for the full CAD set (18 files), plus space to unpack
- Web browser to check the service
- PowerShell for the CAD download command
- Python, SQLite, geometry index, Chroma data and query encoder: bundled in the package
- Optional: DSH AutoRoboMaster mechanical design workbench as the front end

## Build and run

1. Download `RoboMaster-CAD-RAG-v0.5.3-win-x64.zip` from the repository's v0.5.3 release and extract all of it.
2. Double-click `start-rag.cmd` and keep its window open.
3. Open the address shown in that window with `/health` added. The default is `http://127.0.0.1:8765/health`.
4. To use it from the workbench, set `"cad_library_url": "http://127.0.0.1:8765"` in `settings.json` in the workbench root, then restart the workbench.
5. In the workbench, open the mechanism search page and enter a need or part number, for example a swerve module with two 3508 motors.
6. To get all original CAD, open PowerShell in the extracted folder and run `.\get-cad.cmd --all`. If it fails, run the same command again.
7. To get one component, use its card ID: `.\get-cad.cmd rm-803685-014`. Add `--from "<path to zip or folder>"` to import an attachment you already have.
8. In the workbench, download the selected model package, then open the downloaded model to inspect it.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/haku-nomisugiru/robomaster-RAG/blob/main/README.md) | Setup, workbench connection and CAD download commands (Chinese) |
| `docs/usage.md` | Full usage guide and list of CAD sources |
| `reports/HTTP_SERVICE.md` | HTTP API description |
| [`start-rag.cmd`](https://github.com/haku-nomisugiru/robomaster-RAG/blob/main/start-rag.cmd) | Starts the local search service |
| [`get-cad.cmd`](https://github.com/haku-nomisugiru/robomaster-RAG/blob/main/get-cad.cmd) | Downloads, checks and installs original CAD files |
| [`catalog/`](https://github.com/haku-nomisugiru/robomaster-RAG/tree/main/catalog) | Not described in the README; the name suggests the component catalog |
| [`examples/`](https://github.com/haku-nomisugiru/robomaster-RAG/tree/main/examples) | Examples; contents not described in the README |
| [`scripts/`](https://github.com/haku-nomisugiru/robomaster-RAG/tree/main/scripts) | Scripts; contents not described in the README |
| [`requirements-cad.txt`](https://github.com/haku-nomisugiru/robomaster-RAG/blob/main/requirements-cad.txt) | Python dependency list, CAD part; there are separate geometry and vector lists |
| [`tests/`](https://github.com/haku-nomisugiru/robomaster-RAG/tree/main/tests) | Tests; contents not described in the README |

## Good to know

- Covers chassis, suspension, serial legs, swerve modules, robotic arms, grippers and gearboxes. The library index entry says shooters and feeder wheels are left out.
- The library index entry says the CAD comes from 14 forum posts, and that a report in the repository links 23 posts with 40 or more likes.
- The search package does not include the original CAD. Results give component cards, source notes and a link to the original, and `get-cad.cmd` fetches the files.
- The full download includes a three-part RAR archive of the ACE engineer robot, which the tool unpacks automatically.
- Repeat downloads reuse files already present. Results are logged in `runtime/cad-acquisition-report.json`. Existing cards and vectors do not need rebuilding.
- The README covers only the Windows x64 package. It gives no steps for Linux, macOS or running from source, although three Python requirements files are present.
- Without the workbench, the documented route is the HTTP API. The README describes no standalone search page.
- The README does not say how to add your own CAD or rebuild the index, and gives no search accuracy figures. The linked documents were not read for this note.
- The repository is MIT licensed. The CAD comes from other authors' attachments, and the README does not state their license terms, so check each source before reuse.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
