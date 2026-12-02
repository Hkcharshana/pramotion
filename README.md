# Neosys Medicare (Pvt) Ltd – Promotional Web Page

Official single-file promotional landing page for **Neosys Medicare (Pvt) Ltd** (Colombo, Sri Lanka), featuring pre-employment & overseas medical examination details, Sinhala/English guides, live Sri Lanka opening hours (`Asia/Colombo`), and an interactive 3D dark-globe hero showcasing air and maritime destinations.

## Project Files

- `Neosys_Medicare.html` – Self-contained landing page (HTML, CSS, JS, and embedded media)
- `index.html` – Root entry redirect for static branch-based GitHub Pages
- `server.py` – Lightweight Python localhost server (`http://localhost:8080/`)
- `start_localhost.bat` – Windows one-click launcher for local preview
- `.github/workflows/pages.yml` – GitHub Actions workflow for automated GitHub Pages deployment

## Run Locally (Localhost)

Double-click `start_localhost.bat` on Windows, or run:

```bash
python server.py --port 8080 --open
```

Then open [http://localhost:8080/](http://localhost:8080/).

## Push to GitHub

1. Create a new empty repository on GitHub (do **not** initialize with README/gitignore).
2. Connect and push your `main` branch:

```bash
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

3. To publish live with **GitHub Pages**, go to **Settings → Pages → Source** and choose **GitHub Actions** (or **Deploy from a branch → `main` / `/ (root)`**).
