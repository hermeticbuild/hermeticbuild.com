# Hermetic Build website

The site is plain HTML, CSS, and JavaScript. Its entry point is `website/index.html`.

Run the local server with Python 3:

```sh
python3 scripts/preview.py
```

Open [the live preview](http://127.0.0.1:8765/website/). The browser reloads when files under `website/` change.

Changes to `website/` on `main` publish automatically to GitHub Pages.

## Deploy to hermeticbuild.com

Use Node.js 22.12 or newer and Python 3. From the repository root, install Wrangler, run a dry run, and sign in to Cloudflare. `wrangler.jsonc` selects the **Socat** account and the existing `hermeticbuild` Worker serving `hermeticbuild.com`.

```sh
npm ci
npm test
npm run login
npm run deploy
```

The login command uses Cloudflare's device authorization flow. Select **Socat** when approving access.

The deploy command uploads the committed `website/` tree at `HEAD`.
