# SolidWorks setup and file habits for mechanical members (2024)

<!-- source: https://bbs.robomaster.com/article/42406 -->
<!-- section: mechanical/design-skills -->
<!-- about: Short checklist of SolidWorks settings, modeling order, part naming and BOM habits for mechanical members. -->

A 4-page checklist of SolidWorks settings, modeling order, file naming and BOM habits, from a set of mechanical design notes dated September 2024. The author's team is not stated, and nothing in it depends on a season's rules.

[Chinese PDF](https://hz-rm-bbs-web-prod.oss-cn-hangzhou.aliyuncs.com/bbs-prod/df0d0737403d4ef4969f59c7fde58d93/sw%E8%AE%BE%E7%BD%AE.pdf) · [Forum post](https://bbs.robomaster.com/article/42406) · 4 pages

## Key points

- Turn on the freeze bar. It stops finished features from changing by accident and avoids long rebuilds in large models.
- Keep parts virtual (stored inside the assembly) while the concept is still changing, then name and save them together. Save often: virtual parts exist only in the assembly file and cannot be recovered after a crash.
- Turn off mate animation and view transition animation. Set up shortcuts for the Normal To view and the space bar so you can reorient the model quickly.
- Set up separate property cards and templates: machined and sheet metal parts, standard and non-standard assemblies, and drawings (A4/A3 for machined, A4 to A2 for sheet metal). The setup tutorial it refers to is in a chat group, not in this PDF.
- Name library parts by supplier plus order code. Keep the library on the same disk as the project and at most two folders deep, because deeper nesting makes Pack and Go lose references.
- Model in this order: extrude, cut, holes, then fillets and chamfers last so they do not disturb the main features. Use the Hole Wizard for holes because it makes drawings easier later.
- Avoid mirror and pattern features where possible, since they complicate drawings and machinability checks. If early trials got messy, redraw the part cleanly once the design is settled.
- Start formal naming once the prototype is fixed. Assemblies use Project-00-00_A0 and parts use Project-00-00_001_A0: main code, sub-level code (nest further if needed), 3-digit part number, then version.
- Keep all project files in one folder, and separate standard parts and fasteners inside the FeatureManager tree instead.
- For standard-part assemblies, make the inner parts virtual so no outside files are linked, and exclude them from the bill of materials. The BOM is then built from the property cards.

## Where to look

| Pages | Topic |
|---|---|
| 1 | Freeze bar and virtual parts |
| 2 | Animations, shortcuts, templates, parts library naming |
| 3 | Modeling order, naming rules, file layout |
| 4 | Standard part assemblies and BOM |

*Short notes in our own words, written and checked by AI. The original has no open license, so it is not translated in full.*
