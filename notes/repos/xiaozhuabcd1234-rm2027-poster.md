# rm2027-poster: auto-rotating team roster display, Lingye (SUEP), season 2027

<!-- source: https://github.com/xiaozhuABCD1234/rm2027-poster -->
<!-- section: team-admin/media -->
<!-- about: React web app that rotates two full-screen 1920x1080 roster pages, by technical group and by robot project, with names read from two JSON files. -->

Web app that shows the 2027 roster of team Lingye, Shanghai University of Electric Power, on a fixed 1920x1080 screen. Two pages alternate: members by technical group, and staffing of 13 projects by grade and discipline. The README shows previews of both pages. It contains no robot code or CAD.

[Repository](https://github.com/xiaozhuABCD1234/rm2027-poster) · TypeScript · Lingye Lightning (Shanghai University of Electric Power) · 2027 · license: not stated · last change 2026-11-28

## What you need

- Node.js (the README names Node 24 for the tests) and pnpm
- Vite 8, React 19, TypeScript 6, Tailwind CSS 4
- A browser and an HTTP server; opening the built file directly from disk does not work
- Optional: PowerShell (`pwsh`) and Chrome on Windows for the screenshot check script
- Optional: Python for the image comparison scripts

## Build and run

1. Run `pnpm install`, then `pnpm dev` and open http://localhost:5173.
2. Edit `public/data/tech.json` (technical groups) and `public/data/cars.json` (robot projects), then refresh the page. No rebuild is needed.
3. Open `?page=tech` or `?page=cars` to choose the first page. Add `?auto=0` to stop rotation or `?every=6000` to set the interval in milliseconds.
4. Add `?diag=1` after adding names to check for overflow and spacing errors.
5. Run `pnpm build` for output in `dist/`, then `pnpm preview` to serve it on port 4173.
6. Run `pnpm lint` and `pnpm test` to check changes. `pnpm export:roster` writes the roster as Markdown and text files.
7. On Windows, run `pwsh -File scripts/verify.ps1` to save a 1920x1080 PNG of each page to `shots/` and test page rotation.

## Where things are

| Path | What is there |
|---|---|
| `public/data/tech.json` | Technical group roster: cards, colors, widths, subgroups and names |
| `public/data/cars.json` | Robot project roster: project name, group, lead, and crew by grade and discipline |
| `public/assets/` | Team logo and university seal images to replace |
| `src/index.css` | Colors, font sizes, corner radii and layout dimensions |
| `src/App.tsx` | Page order, keyboard control, autoplay setup, loading and error states |
| `src/components/TechRoster.tsx` | Technical group page |
| `src/components/CarMatrix.tsx` | Robot project matrix page |
| `src/data/roster.ts` | Data types, JSON validation and headcount rules |
| `src/hooks/` | Data loading, autoplay, wheel navigation and screen wake lock |
| [`scripts/`](https://github.com/xiaozhuABCD1234/rm2027-poster/tree/main/scripts) | Screenshot, self-check and image comparison scripts |
| [`shots/`](https://github.com/xiaozhuABCD1234/rm2027-poster/tree/main/shots) | Screenshots of both pages |
| [`exports/`](https://github.com/xiaozhuABCD1234/rm2027-poster/tree/main/exports) | Generated roster in Markdown and text, plus a comparison of the two pages |

## Good to know

- No license is stated, so ask the authors before reusing the code. The logo and university seal belong to this team and school and must be replaced.
- The README describes itself as a fork of this repository and names chenzhenzhong12138/rm2027-poster as the maintained one. Check there for newer versions.
- The interface text and data are Chinese. Another team must change names and groups in the two JSON files, and check the header and footer in `src/components/PosterHeader.tsx` and `PosterFooter.tsx`. The README has no guide for this.
- Pages change every 12 s with a 700 ms fade. Rotation pauses when the page is hidden, and the app requests a screen wake lock. Mouse wheel, arrow keys, 1/2, space and F also control it.
- Headcounts are computed from the JSON. Invalid data shows the file and field at fault on screen instead of a blank page.
- Adjacent projects with identical crews in a row merge into one cell. A joint hardware and embedded control entry spans two rows and cannot be combined with separate entries for the same project and grade.
- Layout is tuned for the current roster: 60 people on the first page and 59 across 13 projects on the second. Matrix cells with 3 or more names sit close to the cell edge, a listed open item.
- The dev server can show a blank page after a module is deleted or renamed. Restart `pnpm dev`.
- Screenshots use Chrome with `--headless=old`. The README reports that `--headless=new` gave 1936x1175 images instead of 1920x1080.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
