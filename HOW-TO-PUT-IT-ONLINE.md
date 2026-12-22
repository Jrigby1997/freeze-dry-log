# Putting Freeze dry log online

The code is in the private GitHub repository **Jrigby1997/freeze-dry-log**. Connect it to a host once, and every change pushed to `main` goes live by itself.

## Vercel
1. Sign in at vercel.com with GitHub.
2. Click **Add New → Project** and import `freeze-dry-log`. You may need to click **Adjust GitHub App Permissions** first to give Vercel access to the repository.
3. Click **Deploy**. Leave every setting alone, because `vercel.json` already tells Vercel what to serve.
4. You get an address like `freeze-dry-log.vercel.app`.

## Netlify
1. Sign in at netlify.com with GitHub.
2. Click **Add new site → Import an existing project → GitHub**, then pick `freeze-dry-log`.
3. Click **Deploy**. Leave every setting alone, because `netlify.toml` already tells Netlify what to serve.
4. Rename the site under **Site configuration → Change site name**.

If you already made a site by dragging the zip onto Netlify, you can delete it, or link it to the repository under **Site configuration → Build & deploy → Link repository**.

## Making changes
Edit `index.html`, run `python build_site.py`, then commit and push. The host deploys it within about a minute, and phones pick up the new version the next time the app is opened with signal.

## What to tell people
- **Install it:** open the link in Safari on iPhone, tap Share, then **Add to Home Screen**. On Android, open it in Chrome, tap ⋮, then **Add to Home screen**.
- **Their data stays on their own phone.** Nobody else sees it, and there's no sign-in.
- **Back it up:** go to My equipment and tap **Save a backup**, then email it to yourself every so often.
