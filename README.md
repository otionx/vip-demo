# VIP application prototype (demo)

Clickable demo of the Vedam Infra Projects application. All names and figures are sample data.
Nothing is saved: the data resets every time the page is refreshed.

**Current version: 3.6** (see `CHANGELOG.md` for what changed in each version)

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
