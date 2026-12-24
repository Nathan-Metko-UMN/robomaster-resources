# solidworks-tools: SolidWorks 2026 macro, add-in and STEP export script (HLX-CPU)

<!-- source: https://github.com/HLX-CPU/solidworks-tools -->
<!-- section: tools/other -->
<!-- about: SolidWorks 2026 tools: a macro that dimensions many equal circles, an add-in for circle selection and text notes, and a script that exports assemblies as per-part STEP files. -->

Three Windows tools for mechanical design in SolidWorks: a macro that dimensions many equal circles at once, an add-in that selects under-defined circles and adds text notes, and a script that exports an assembly as STEP files plus a JSON list. Personal project by HLX-CPU, not tied to a robot or a named team.

[Repository](https://github.com/HLX-CPU/solidworks-tools) · C# · license: MIT · last change 2026-11-23

## What you need

- Windows 10 or 11, x64
- SolidWorks 2026 SP0.0 (API 34.0.0), the only version tested
- Licensed copy of SolidWorks
- .NET Framework 4.8 (its built-in csc compiler is used; Visual Studio not needed)
- PowerShell
- Administrator rights to install the add-in (not needed for the macro)

## Build and run

1. Add-in: extract the version 1.2 installer zip from `solidworks-sketch-tools/` to a folder that is not on drive C.
2. Double-click `Install.cmd` and accept the administrator prompt. It finds SolidWorks through the registry, compiles against the local interfaces and installs.
3. Save your work, restart SolidWorks, then check under Tools > Add-Ins that the sketch tools add-in is enabled.
4. To set the paths yourself, run `.\Setup.ps1 -SolidWorksPath '<SolidWorks folder>' -InstallRoot 'E:\SolidWorksSketchTools'`.
5. To build from source, in an administrator PowerShell run `.\Build.ps1 -SolidWorksPath '<SolidWorks folder>'`, then `.\Install.ps1` with the same parameter.
6. Circle macro: open a part, edit a 2D sketch, choose Tools > Macro > Run and pick `solidworks-circle-diameter/BatchCircleDiameter.swb`. Enter a diameter, for example `8` for 8 mm.
7. To undo a whole batch of circle dimensions, run `undoLastBatch` from the same macro module.
8. Assembly export: `.\export_native_assembly.ps1 -Source 'D:\design\gearbox.SLDASM' -OutputDirectory 'D:\out\gearbox'`.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/HLX-CPU/solidworks-tools/blob/main/README.md) | Overview, installation, limits (Chinese) |
| [`solidworks-circle-diameter/BatchCircleDiameter.swb`](https://github.com/HLX-CPU/solidworks-tools/blob/main/solidworks-circle-diameter/BatchCircleDiameter.swb) | Circle dimension macro, ready to run |
| [`solidworks-circle-diameter/BatchCircleDiameterCore.bas`](https://github.com/HLX-CPU/solidworks-tools/blob/main/solidworks-circle-diameter/BatchCircleDiameterCore.bas) | VBA source with `main` and `undoLastBatch` |
| [`solidworks-circle-diameter/verify/`](https://github.com/HLX-CPU/solidworks-tools/tree/main/solidworks-circle-diameter/verify) | C# test code and the PowerShell script that runs it against a live SolidWorks |
| [`solidworks-sketch-tools/SketchToolsAddin.cs`](https://github.com/HLX-CPU/solidworks-tools/blob/main/solidworks-sketch-tools/SketchToolsAddin.cs) | Add-in entry point and command registration |
| [`solidworks-sketch-tools/SketchCommands.cs`](https://github.com/HLX-CPU/solidworks-tools/blob/main/solidworks-sketch-tools/SketchCommands.cs) | Command IDs and the conditions that enable each command |
| [`solidworks-sketch-tools/CircleSelection.cs`](https://github.com/HLX-CPU/solidworks-tools/blob/main/solidworks-sketch-tools/CircleSelection.cs) | Selection of under-defined circles |
| [`solidworks-sketch-tools/PartNote.cs`](https://github.com/HLX-CPU/solidworks-tools/blob/main/solidworks-sketch-tools/PartNote.cs) | Text notes on parts; `AssemblyNote.cs` does the same for assemblies |
| [`solidworks-sketch-tools/Setup.ps1`](https://github.com/HLX-CPU/solidworks-tools/blob/main/solidworks-sketch-tools/Setup.ps1) | Setup script with SolidWorks path and install folder parameters |
| [`solidworks-sketch-tools/Verify.ps1`](https://github.com/HLX-CPU/solidworks-tools/blob/main/solidworks-sketch-tools/Verify.ps1) | Add-in tests; switches `-PartNote` and `-AssemblyNote` |
| [`export_native_assembly.ps1`](https://github.com/HLX-CPU/solidworks-tools/blob/main/export_native_assembly.ps1) | Single-file assembly exporter, PowerShell with inline C# |

## Good to know

- The macro adds driving dimensions to a batch of under-defined full circles and links them, so changing one value updates the whole group.
- The exporter writes one STEP file per unique part or configuration, `assembly.step`, and `native_export.json` with instance names, transforms, materials, volumes, SHA-256 hashes and errors.
- The exporter does not save any native SolidWorks document and compares source file hashes before and after. On failure it exits with code 1 and keeps diagnostics.
- Notes are native SolidWorks annotations; save the file yourself. Part note: open the part alone, exit the sketch, select a face, edge or vertex. Assembly note: at assembly level, select a visible, resolved part. Circle selection: while editing a 2D sketch.
- The README says other SolidWorks versions usually work, but they are untested. Rebuild the add-in with the target computer's SolidWorks folder and check it again there.
- The default install folder is `D:\SolidWorksSketchTools`. On a computer without a D drive, set `-InstallRoot`.
- The add-in DLL has no digital signature, so SolidWorks or company security software may show a warning.
- A toolbar button for the macro needs manual setup: save the `.bas` source as `.swp` in the macro editor, then bind it. Undo across two separate button presses also has to be set up and checked locally.
- The usage guides and test reports are in Chinese. MIT license: commercial use is allowed if the copyright notice is kept.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
