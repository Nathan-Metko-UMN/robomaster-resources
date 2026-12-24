# QUST_RM_Website: Flask team website with page editor, YKTKEMIAO (Qingdao UST), 2026

<!-- source: https://github.com/11115544/QUST_RM_Website -->
<!-- section: tools/team-software -->
<!-- about: Flask website for a RoboMaster team with in-browser Markdown editing, uploads, and sections for history, awards, media, recruiting and sponsorship. -->

A Python Flask website that presents a RoboMaster team and lets members edit its pages in the browser. Made by YKTKEMIAO of Qingdao University of Science and Technology. It covers team history, awards, media, recruiting and sponsorship. It contains no robot code.

[Repository](https://github.com/11115544/QUST_RM_Website) · TypeScript · YKT (Qingdao University of Science and Technology) · 2026 · license: not stated · last change 2026-03-07

## What you need

- Python with pip (version not stated in the README)
- Flask and the other packages in `requirements.txt`
- Windows for the double-click start script; otherwise a terminal
- A web browser

## Build and run

1. Open a terminal in the project folder and run `pip install -r requirements.txt` (first time only).
2. Start the site with `python app.py`, or on Windows double-click the `.bat` file in the top folder.
3. Open `http://127.0.0.1:5001`. The `.bat` file normally opens it after 1 to 2 seconds.
4. From another device on the same local network, open `http://<host IP>:5001`.
5. Add or change sections, categories and pages on the site's management page, or edit `data/sections.json` directly.
6. Open a page and choose edit to write Markdown, paste images with Ctrl+V, or upload images, videos and files.
7. Stop the site with `Ctrl+C` or by closing the command window.

## Where things are

| Path | What is there |
|---|---|
| [`README.md`](https://github.com/11115544/QUST_RM_Website/blob/main/README.md) | Start instructions, site structure and editing guide, in Chinese |
| [`app.py`](https://github.com/11115544/QUST_RM_Website/blob/main/app.py) | Main Flask program; running it starts the site |
| [`requirements.txt`](https://github.com/11115544/QUST_RM_Website/blob/main/requirements.txt) | Python dependencies |
| `data/sections.json` | List of sections, categories and pages, with id, name, brief and icon |
| [`content/`](https://github.com/11115544/QUST_RM_Website/tree/main/content) | Page text as Markdown, stored as section/category/page.md |
| [`templates/`](https://github.com/11115544/QUST_RM_Website/tree/main/templates) | HTML templates for the home, section, page, edit and management views |
| [`static/`](https://github.com/11115544/QUST_RM_Website/tree/main/static) | CSS, plus uploaded files under `uploads/`, sorted by section, category and page |
| [`REQUIREMENTS_MAP.md`](https://github.com/11115544/QUST_RM_Website/blob/main/REQUIREMENTS_MAP.md) | By its name, maps the requirements list to the site; not described in the README |
| [`src/`](https://github.com/11115544/QUST_RM_Website/tree/main/src) | Not explained in the README; sits beside Next.js and TypeScript config files |
| [`prisma/`](https://github.com/11115544/QUST_RM_Website/tree/main/prisma) | Not explained in the README; the name suggests a Prisma database setup |

## Good to know

- Page text is stored in Markdown files and the page structure in one JSON file. The README describes no database.
- The README mentions no login or access control for editing, uploading or management. Check `app.py` before exposing the site beyond a trusted network.
- The top folder also holds Next.js, Tailwind, Prisma and Vercel files, and GitHub lists TypeScript as the main language. The README covers only the Flask version and does not explain these files.
- Another team must replace the text in `content/`, the uploads in `static/uploads/`, the section list in `data/sections.json` and any team branding.
- The terminal example in the README uses the author's own Windows path. Use your own project folder instead.
- The top folder has a setup guide, a deployment guide and a Word requirements list, all with Chinese file names. Their contents were not reviewed for this note.
- No license is stated, so the terms for reuse are unclear. Ask the authors before reusing the code.
- Created 2026-02-07, last changed 2026-03-07, 0 stars. The README reports no tests and lists no known problems.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
