# Rahul Vishwakarma — Portfolio

A static HTML, CSS and JavaScript portfolio. There is no build step, no backend and no API keys.

## Files
- `index.html`, `projects.html`, `skills.html`, `profiles.html`, `about.html`, `terminal.html`, `contact.html`
- `style.css`, `app.js` (navigation, chart, copy button), `terminal.js` (terminal commands)
- `vercel.json` (clean URLs and basic headers)
- `build.py` regenerates the HTML pages. Optional: run `python3 build.py` after editing it.

## Run locally
```
python3 -m http.server 8000
```
Open http://localhost:8000

## Deploy to Vercel (dashboard)
1. Push this folder to a new GitHub repository (the files must be at the repository root).
2. Sign in at https://vercel.com with GitHub and click **Add New → Project**.
3. Import the repository.
4. Framework Preset: **Other**. Leave Build Command and Output Directory empty.
5. Click **Deploy**. Your site will be live at a `.vercel.app` address.

## Deploy with the CLI
```
npm i -g vercel
vercel --prod
```

## Updating content
Edit the text in `build.py` (or directly in the `.html` files), then redeploy.
