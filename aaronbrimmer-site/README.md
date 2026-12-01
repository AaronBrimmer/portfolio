# aaronbrimmer.com

Plain HTML version of my portfolio. No JavaScript, no animations.

## Files

- `index.html`: home page (about, project list, resume, contact)
- `projects/*.html`: one page per project
- `style.css`: the only styling
- `images/`: photos and videos (filled in automatically on the first publish)
- `resume.pdf`: filled in automatically on the first publish
- `framer-assets.txt`: list of files to copy off Framer on the first publish
- `publish-workflow.yml`: copy of the publishing script (the live one is in `.github/workflows/`)

## Editing

Open a file on GitHub, click the pencil icon, change the text, and click "Commit changes". The site updates in about a minute.

To add a photo: upload it into `images/`, then add `<figure><img src="../images/NAME.jpg" alt=""></figure>` where you want it on a project page.

To add a project: copy one of the files in `projects/`, rename it, edit it, and add a line for it in the project list in `index.html`.
