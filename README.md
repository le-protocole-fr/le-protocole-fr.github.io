# Le Protocole – website

One-page site for the YouTube channel **Le Protocole**, hosted free on GitHub Pages.

- `index.html` – the whole site (no cookies, no trackers, YouTube loads only after a click).
- `assets/` – logo, banner, favicon.
- `episodes.json` – episode list, updated automatically every 3 hours by `.github/workflows/update-episodes.yml`.

## Setup
1. In `index.html`, set the YouTube and Facebook links in `CONFIG`.
2. Repo Settings → Secrets and variables → Actions → Variables: add `CHANNEL_ID` (the channel id starting with `UC…`).
3. Repo Settings → Pages: deploy from branch `main`, folder `/ (root)`.
4. Actions → "Update episodes" → Run workflow, once, to fill the list.
