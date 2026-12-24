# langya_website: team website and reusable template, HUST Langya

<!-- source: https://github.com/HUSTLYRM/langya_website -->
<!-- section: team-admin/media -->
<!-- about: Low-code team website template from HUST Langya with awards, projects, member profiles, blog and news, hosted on GitHub Pages. -->

Source of the official website of Langya, the RoboMaster team of Huazhong University of Science and Technology, also offered as a template for other teams. It shows awards, projects, ranked member profiles, blog posts and news, and deploys to GitHub Pages. It contains no robot code.

[Repository](https://github.com/HUSTLYRM/langya_website) · HTML · LANGYA (Huazhong University of Science and Technology) · license: BSD-3-Clause · last change 2026-06-29

## What you need

- GitHub account with Actions and GitHub Pages
- Docker Desktop (recommended) or Docker, only for local preview
- Base project: Lab Website Template by Greene Lab

## Build and run

1. On GitHub, click `Use this template` to create your own repository.
2. Open the `Actions` page and run the `first-time-setup` workflow.
3. Edit the site configuration file (`_config.yaml` in the file list) and set at least `title` and `description`.
4. In the GitHub Pages settings, choose the `gh-pages` branch as the source. The site deploys after a few minutes.
5. To preview a change online, open a pull request. GitHub Actions builds a live preview and posts the link in a pull request comment.
6. To preview locally, start Docker, clone your repository and run `./.docker/run.sh` from its root. The first run takes about 2 minutes to install dependencies.
7. Open `http://localhost:4000`. Pages refresh as files change, but changes to `_config.yaml` need a manual refresh.

## Where things are

| Path | What is there |
|---|---|
| [`_config.yaml`](https://github.com/HUSTLYRM/langya_website/blob/main/_config.yaml) | Site name, description, icon and theme settings |
| [`_members/`](https://github.com/HUSTLYRM/langya_website/tree/main/_members) | Team member profiles |
| [`_awards/`](https://github.com/HUSTLYRM/langya_website/tree/main/_awards) | Team award entries |
| [`_projects/`](https://github.com/HUSTLYRM/langya_website/tree/main/_projects) | Team project entries |
| [`_patents/`](https://github.com/HUSTLYRM/langya_website/tree/main/_patents) | Team patent entries |
| [`_posts/`](https://github.com/HUSTLYRM/langya_website/tree/main/_posts) | Blog posts |
| [`_news/`](https://github.com/HUSTLYRM/langya_website/tree/main/_news) | News articles |
| [`.docker/`](https://github.com/HUSTLYRM/langya_website/tree/main/.docker) | Local preview setup, including `run.sh` |
| [`CNAME`](https://github.com/HUSTLYRM/langya_website/blob/main/CNAME) | Custom domain file; check it before you deploy a copy |
| [`index.md`](https://github.com/HUSTLYRM/langya_website/blob/main/index.md) | Home page source |
| [`generate_member.py`](https://github.com/HUSTLYRM/langya_website/blob/main/generate_member.py) | Python script, by its name for generating member entries; not explained in the README |
| [`sponsor/`](https://github.com/HUSTLYRM/langya_website/tree/main/sponsor) | Sponsor page folder, by its name; not described in the README |

## Good to know

- The README says no programming is needed: a new team mainly edits configuration and content files.
- Members can be shown by rank, such as captain, vice captain, technical lead and regular member, and linked to their awards and projects. Blog posts can link to members, projects and awards.
- The README calls the main settings file `_config.yml` in places, but the file in the repository is `_config.yaml`.
- The repository is also Langya's own site, so expect to replace its members, awards, news, images and `CNAME` domain with your own.
- The README is in Chinese. For further configuration it points to the Lab Website Template documentation: https://greene-lab.gitbook.io/lab-website-template-docs
- A video tutorial is on Bilibili: https://www.bilibili.com/video/BV1M79HYJEeu/. The live site is given as http://www.hustlangya.fun.
- Docker may need special network settings to download its dependencies, according to the README.
- The README does not document the fields used in member, award or project files, the `_events/` folder or `generate_member.py`. Use the existing entries as examples.
- GitHub lists the license as BSD-3-Clause. See `LICENSE.md` for the terms.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
