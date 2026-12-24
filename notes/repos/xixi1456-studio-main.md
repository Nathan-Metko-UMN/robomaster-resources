# FEVER recruiting-talk website: reusable Next.js template (2027 season)

<!-- source: https://github.com/xixi1456/studio-main -->
<!-- section: team-admin/recruiting -->
<!-- about: Next.js 13 website that team FEVER projects at its 2027 recruiting talk, with text kept in data files so another team can adapt it; site text is in Chinese. -->

Website that team FEVER (Hebei Vocational University of Industry and Technology) projects during its recruiting talk. One scrolling home page covers the contest, team, five technical groups, training path and sign-up; separate pages cover six robots. The code is laid out for reuse, but some links and text are still placeholders.

[Repository](https://github.com/xixi1456/studio-main) · JavaScript · FEver (Hebei Vocational University of Industry and Technology) · 2027 · license: MIT · last change 2026-11-23

## What you need

- Node.js with npm (version not stated)
- Next.js 13 (App Router)
- Tailwind CSS 3
- Framer Motion
- Mona Sans font, included in `src/fonts/`

## Build and run

1. Install dependencies with `npm install`.
2. Start the local site with `npm run dev`, then open http://localhost:3000.
3. Set your team name in `src/data/site.js` (`name`, `nameCn`, `fullName`) and replace the FEVER text in `src/components/Logo.jsx`.
4. In `src/data/site.js`, replace the placeholder `contact.email`, `contact.location` and `social` links.
5. Overwrite `public/images/join/qrcode.png` with your own sign-up QR code. No code change is needed.
6. Rewrite the text in `src/data/`, and check the `journey` timelines in `projects.js` and `techStack.js` against what your team really did.
7. Replace the robot pictures in `public/images/robots/` with transparent 440 x 440 PNG files, keeping the names `hero.png`, `infantry.png`, `engineer.png`, `sentry.png`, `aerial.png`, `dart.png`.
8. Run `npm run build` before deploying; it produces static pages.

## Where things are

| Path | What is there |
|---|---|
| `src/data/site.js` | Team name, slogan, contacts, social links, recruiting QR code, navigation |
| `src/data/projects.js` | Six robots: card text and a nine-part breakdown for each detail page |
| `src/data/recruitment.js` | Five groups (mechanical, vision, embedded control, hardware, operations) and the training path |
| `src/data/team.js` | Founding, affiliation, size, advisors, resources, past results |
| `src/data/techStack.js` | Contest explanation and engineering-process data still used by older project pages |
| `src/app/page.jsx` | Home page shown at the recruiting talk |
| `src/app/` | Routes, including `projects/`, `team/`, `join/` and `layout.jsx` |
| `src/components/` | Page sections such as Hero, About, TechStack and Projects, plus `Logo.jsx` |
| `src/config/site.js` | Search-engine and social-sharing settings |
| `public/images/` | Robot pictures and the QR code; also the place for workshop, team and logo images |
| [`tailwind.config.js`](https://github.com/xixi1456/studio-main/blob/main/tailwind.config.js) | Tailwind CSS configuration |

## Good to know

- This is a website only. The README describes no robot code, CAD or electronics to download.
- The site text is in Chinese, so an American team would have to rewrite all of `src/data/` in English. The README says page text is kept there and not in the components.
- The README warns that the project timelines were written from a template and must be checked. Do not treat them as FEVER's real history or results.
- By design it has no admin panel, login, database, content management system, online registration or WebGL. The stated goal is a stable site that also opens without internet.
- A `supabase/` folder and `.env.example` are present although the README says there is no database. Their purpose is not explained.
- Animation is limited to page entry, scrolling and hover because the computer and projector at a talk may be weak. Layouts cover phone, tablet, laptop and 16:9 projection.
- The style uses a dark background `#0A0A0A` and a single accent color, `#FF4D2E`. The README asks maintainers not to add a second accent.
- The `.next/` build output folder is in the repository, so the download holds generated files as well as source.
- GitHub lists the license as MIT; the text is in `LICENSE.md`. The README does not say whether the license also covers the photos, logo and robot pictures.

*Written and checked by AI from the README and the file list, December 2026. The code was not run.*
