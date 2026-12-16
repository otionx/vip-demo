# VIP application prototype (demo)

Clickable demo of the Vedam Infra Projects application. All names and figures are sample data.
From Version 3.6 the data you enter is saved in your browser on that device, so it is still there after closing and reopening. It is not shared between devices or people. Use Settings > Rules > Reset to the sample data to start fresh.

**Current version: 7.1** (see `CHANGELOG.md` for what changed in each version)

## Files
- `index.html` - the whole demo
- `logo.png`, `logo-dark.png`, `logo-mark.png`, `logo-dark-mark.png` - logo images (keep them beside index.html)

## Put it online with GitHub Pages
1. Create a new repository on GitHub (for example `vip-demo`).
2. Upload these five files to the root of the repository (Add file > Upload files > Commit).
3. Open Settings > Pages. Under "Build and deployment", choose "Deploy from a branch",
   branch `main`, folder `/ (root)`, then Save.
4. After a minute or two the link appears on the same page:
   `https://<your-username>.github.io/vip-demo/`
5. Share that link with the client.

## Notes for testers
- Use the "Viewing" dropdown to switch between the office app, the associate app,
  the customer app and the joining form.
- Do not enter real Aadhaar, PAN or bank numbers. Use made-up values.
- Receipts: the Print button opens the printer dialog, and "Save as PDF" downloads the receipt.

## Files

- `index.html` and the logo images: the app.
- `ocr/`: the text reader used to read plot numbers and sizes from layout drawings (Tesseract.js, Apache 2.0 licence). Keep this folder next to `index.html`.
- `bonanza-goa-bg.jpg`: the banner picture for the sample Year-end Bonanza, with the title and plane removed so the app can animate them. Keep it next to `index.html`.
- `bonanza-goa-sea.png`: marks the sea area of that banner for the wave animation. Keep it next to `index.html`.
- `sw.js`: lets follow-up alarms show as screen notifications. Keep it next to `index.html`.
