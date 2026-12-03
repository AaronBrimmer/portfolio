---
name: add-portfolio-project
description: Turn a project write-up (a .docx, pasted text, or notes to write from) plus a folder of photos into a new project page on aaronbrimmer.com (repo AaronBrimmer/portfolio), show it for review, and push it to GitHub only after approval. Use when the user wants to add, draft, or publish a portfolio project page, or edit the write-up for one.
---

# Add a project to aaronbrimmer.com

The site is plain HTML/CSS in the GitHub repo `AaronBrimmer/portfolio`. A push to `main` publishes it to aaronbrimmer.com through GitHub Pages in about a minute. There is no build step and no JavaScript.

The goal is **one round of questions, one draft, one approval, one push**. Don't drip-feed questions or make the user correct things the rules below already settle.

## 0. Work in the repo

- If the session is not in a clone of `AaronBrimmer/portfolio`, clone it (`git clone https://github.com/AaronBrimmer/portfolio.git`) and work there. Run `git pull` first.
- Read `style.css` and one existing page in `projects/` (for example `projects/hv-connectors.html`) so the new page matches the site. Use [reference/page-template.html](reference/page-template.html) as the skeleton. It shows every component the stylesheet supports.

## 1. Read the inputs

- **Write-up .docx:** run `python -I -X utf8 scripts/docx_extract.py "<docx>"`. It prints the text, then every hyperlink as `text => URL`. Hyperlinks matter: "CAD available here" links are usually Onshape URLs. Keep every link from the doc, and drop the `?renderMode=...&uiState=...` query from Onshape URLs.
- **Pasted text or no draft:** if the user wants help writing, interview them briefly (what it is, why they built it, how it works, how it was tested, what it cost), then draft.
- **Photos:** look at each one, so captions and alt text are accurate and you know which shows what. The doc's `[PHOTO: ...]` markers say where each photo goes.

## 2. Ask everything missing, once

Before drafting, list the gaps in a single message and ask for all of them at once. Typical gaps: test results (voltage, time, leakage, pressure), cost, ratings and part numbers, which photo is the hero, CAD/code links, anything ambiguous in the draft. Ask with AskUserQuestion when the answers are choices. Never invent numbers, results, or specs. If the user says to skip something, leave it out; don't use placeholders.

## 3. Draft the page

**Writing**
- Keep the user's voice and first person. Tighten; don't pad.
- Fix spelling and grammar, capitalize brand names properly, and fix unclear or contradictory sentences.
- Order: hook line, intro (the problem), then sections, then "Testing and results", then "Files".
- No emojis anywhere.
- No "Lessons learned" section unless the user supplies one.
- Use the user's numbers exactly. Put a space between number and unit: `30 kV`, `20 mA`.

**Layout** (all classes already exist in `style.css`)
- `.hero`: one strong photo at the top, cropped to 2:1. Optional.
- `.stats`: 2 to 4 headline numbers, only ones the user gave.
- `.compare` table: when the project has several variants.
- `.photo-row`: photos side by side at the same height. Set `style="--r:<w/h>"` on each figure from the ratios printed by `resize_photos.py`. Pick groupings so each row is about 150 to 300 px tall: height ≈ 840 / (sum of ratios).
- `figure.narrow`: a tall or square photo alone, capped at 560 px wide.
- `figure.diagram`: CAD section views and labeled drawings get a white card. Add `narrow` if the diagram is not wide.
- `dl.specs`: part-by-part design descriptions.
- Every `<img>` gets `width`, `height` and real `alt` text, and sits inside `<a href>` to the full image.
- Never let a single photo run full width if it would be taller than about 450 px. Pair it, or use `narrow`.
- Use the exact header, nav, back link, footer and goatcounter script of the existing pages.

**Files**
- Pick a short slug, for example `hv-connectors`. The page goes in `projects/<slug>.html`.
- Photos: `python -E -P -X utf8 scripts/resize_photos.py "<photo folder>" images <short-prefix>`. This caps them at 1600 px and copies them into `images/` with descriptive names. Pillow is needed: `python -m pip install --user pillow`. If HEIC files are skipped, ask the user to export them as JPEG.
- Add a card to `index.html` as the **first** `<li>` in `<ul class="projects">`. New projects always go first. Card image: usually the hero photo.
- Only change `style.css` if a genuinely new component is needed. Add classes; never restyle existing ones, because every page shares the file.

## 4. Review

- Show the page. In the desktop app, serve the repo locally (`python -m http.server <port> --bind 127.0.0.1` from the repo root, via preview_start) and open `projects/<slug>.html` in the browser pane. `file://` previews won't load CSS or images. Check desktop width and a phone width (375 px), and that every image loads.
- Where there is no browser pane (a cloud session), give the user the page file, and name the photos used in each section.
- Summarize what changed from their draft in a few bullets: rewording, anything moved or dropped, which links went where.
- Then ask for approval. **Do not commit or push until the user approves.** Apply requested changes and show the page again.

## 5. Publish (only after approval)

- Stage only this project's files: `projects/<slug>.html`, `images/<prefix>-*`, `index.html`, and `style.css` if it changed.
- Commit on `main` with a message like `Add <Project Title> project page`, ending with the session's co-author line. Then `git push origin main`.
- Confirm it is live: poll `https://aaronbrimmer.com/projects/<slug>.html` every 20 seconds for up to about 3 minutes until it returns 200. Report the live URL and the commit hash.
- If the push is rejected because the remote moved, `git pull --rebase` and push again. Never force-push.
