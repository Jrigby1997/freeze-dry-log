# Freeze dry log

A phone-friendly freeze-drying logbook and rehydration calculator. You weigh each tray before and after drying, using saved empty tray weights with or without the lid. Then you weigh each filled mylar bag or jar, and the app tells you how much water to add back to that bag.

A new batch asks only for the before weights. Come back to it when the dryer finishes and tap **Add after weights**.

Everyone's data stays on their own phone, and there's no sign-in. People can back up to a file from **My equipment**.

## Files

- `index.html`: the app source. This is also the version that runs as a Claude artifact.
- `build_site.py`: builds the stand-alone website into `site/`. Run `python build_site.py` after changing `index.html`, and commit `site/` along with it.
- `site/`: what gets hosted. It holds the page, the icons, the home-screen manifest, and the offline service worker.
- `netlify.toml` / `vercel.json`: tell Netlify or Vercel to serve `site/` with no build step.

## Hosting

Connect this repository to Netlify or Vercel. Every push to `main` then goes live automatically, and phones get the new version the next time the app is opened with signal.
