# Infantry mechanical design archive: two generations of SolidWorks CAD (team not stated)

<!-- source: https://github.com/SamWongC/robomaster-infantry-mechanical-design -->
<!-- section: mechanical/infantry -->
<!-- about: SolidWorks CAD, drawings, BOMs and test videos for two generations of infantry chassis and gimbals, with omni wheels and a parallelogram wheel mechanism; assemblies unchecked. -->

SolidWorks assemblies, manufacturing drawings, BOMs and historical test videos for first- and second-generation RoboMaster infantry robots, including a balancing infantry gimbal. The team and season are not stated. The uploader has not opened or rebuilt the assemblies to check them.

[Repository](https://github.com/SamWongC/robomaster-infantry-mechanical-design) · license: not stated · last change 2026-10-16

## What you need

- SolidWorks (version not stated)
- Git LFS, used for the CAD files and videos

## Build and run

1. Install Git LFS, then clone: `git clone https://github.com/SamWongC/robomaster-infantry-mechanical-design`
2. Run `git lfs pull` in the clone to get the actual CAD and video files. A GitHub ZIP download may contain only pointers.
3. Keep the whole `source` tree as it is. Do not rename parts, flatten folders or merge same-named parts across generations, because assemblies may depend on those paths.
4. Open a main assembly (`.SLDASM`) using the links in the README table. Folder and file names are in Chinese.
5. If SolidWorks asks for a missing reference, look for it inside the same source package. Absolute references outside the archive may need manual repair.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/SamWongC/robomaster-infantry-mechanical-design/blob/main/README.md) | English and Chinese guide with a table linking each package to its suggested main assembly |
| `docs/FILE_INDEX.md` | Index of documents and videos, including inspection and maintenance records |
| source/ (second-generation competition assembly) | Main assembly of the second-generation infantry; README table row 1 |
| source/ (second-generation chassis) | Chassis main assembly; README table row 2 |
| source/ (second-generation balancing infantry gimbal) | Gimbal assembly in a nested folder of the same name; README table row 3 |
| source/ (second-generation chassis parts package) | Manufacturing drawings and BOMs; README table row 4 |
| source/ (first-generation chassis, 11.23) | Omni wheel infantry chassis main assembly; README table row 5 |
| source/ (first-generation gimbal, 11.23) | Gimbal main assembly; README table row 6 |
| source/ (parallelogram wheel mechanism 2.0) | Wheel mechanism assembly, plus mid-term videos of translation, turning and a ramp climb; README table row 7 |
| source/ (omni wheel) | Complete omni wheel assembly; README table row 8 |
| [`SOURCE_MANIFEST.csv`](https://github.com/SamWongC/robomaster-infantry-mechanical-design/blob/main/SOURCE_MANIFEST.csv) | Manifest of the source files |
| [`EXCLUDED_FILES.csv`](https://github.com/SamWongC/robomaster-infantry-mechanical-design/blob/main/EXCLUDED_FILES.csv) | List of files left out of the archive; check it if a part is missing |

## Good to know

- The suggested main assemblies were picked from file names only. Nobody opened, rebuilt or checked them for missing references before upload.
- No version is marked as final. The second-generation competition folder is labeled regional, but its main assembly file is labeled provincial competition.
- One video file name mentions a 15 degree ramp climb with a real-time power display. The README says the angle comes from the file name and was not measured independently.
- No firmware, control software or verified simulation project was identified in the archive.
- The README gives no dimensions, mass, motor models, reduction ratios or design reasoning. Those would have to come from the CAD, drawings and BOMs.
- No license is stated. The README says supplier components and team materials keep their original context, so ask the owner about reuse terms.
- The repository was created on 2026-10-15 and last changed on 2026-10-16. That is the upload date; the age of the designs is not stated.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
