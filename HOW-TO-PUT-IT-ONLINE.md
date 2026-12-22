# Putting Freeze dry log online

The `site` folder is the whole app: a web page, its icons, and two small files that let phones install it and open it without signal. Any free static host works. Netlify is the simplest.

## Netlify (about 5 minutes)

1. Make a free account at netlify.com. Sites made without an account are deleted after a short time.
2. Go to **app.netlify.com/drop** and drag the **site** folder (or `freeze-dry-log-site.zip`) onto the page.
3. You get an address like `random-name-123.netlify.app`. To rename it, open **Site configuration → Change site name**, for example `freeze-dry-log`, which gives `freeze-dry-log.netlify.app` if that name is free.
4. Open that address on your phone and check that it works, then send it to your mom.

## Updating it later

1. Run `python build_site.py` in this folder to rebuild `site` from `index.html`.
2. In Netlify, open the site and go to **Deploys**, then drag the new `site` folder onto the page.

Phones pick up the new version the next time the app is opened with signal.

## What to tell people

- **Install it:** open the link in Safari on iPhone, tap Share, then **Add to Home Screen**. On Android, open it in Chrome, tap ⋮, then **Add to Home screen** (or **Install app**).
- **Their data stays on their own phone.** Nobody else sees it, you included, and there's no sign-in.
- **Back it up:** go to My equipment and tap **Save a backup**, then email it to yourself every so often. On a new phone, use **Restore from a backup** and choose **Open a backup file**.
