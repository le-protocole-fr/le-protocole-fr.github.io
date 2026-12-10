# Le Protocole – website

One-page site for the YouTube channel **Le Protocole**, hosted free on GitHub Pages.

- `index.html` – the whole site (no cookies, no trackers, YouTube loads only after a click).
- `assets/` – logo, banner, favicon.
- `episodes.json` – episode list, updated automatically every 3 hours by `.github/workflows/update-episodes.yml`.

## Setup
1. In `index.html`, set the YouTube and Facebook links in `CONFIG`.
2. Channel id is set in `scripts/update_episodes.py` (UCgVR96QlJo3IdZPCPi0jHKg); a repo variable `CHANNEL_ID` overrides it.
3. Repo Settings → Pages: deploy from branch `main`, folder `/ (root)`.
4. Actions → "Update episodes" → Run workflow, once, to fill the list.
