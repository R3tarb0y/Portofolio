# V5 Deployment Addendum

See [`DEPLOY_V5_LANGKAH_DEMI_LANGKAH.md`](DEPLOY_V5_LANGKAH_DEMI_LANGKAH.md) for hosting the original websites on Laravel/PHP and real trained AI models on GPU/CPU.

# BEYOND THE CODE — Cosmic Portfolio V4

Personal engineering portfolio for **Muhammad Reza Putra Anisi** · [GitHub](https://github.com/R3tarb0y) · [LinkedIn](https://www.linkedin.com/in/muhammad-reza-putra-anisi-304b671ba/)

A cinematic static website with personal story, career timeline, eight GitHub project case studies, wormhole navigation, **six interactive web-application previews**, and **four browser-based AI/data playground experiments**.

## New in V4: Live Applications Studio

`/live-apps/` now lets visitors **click and interact with six web demos inside the portfolio**. Each demo can also open in its own full browser tab. The app studio supports simulated desktop and mobile viewport sizes.

| Public link after deployment | What the visitor can actually do | Transparency |
|---|---|---|
| `/apps/drone-operations/` | Search asset/spare/approval records, add example entries, approve, update sample quantities, export CSV | Frontend reconstruction using synthetic data, **not** the original Laravel server |
| `/apps/procurement-platform/` | Explore PO/product/goods-movement examples, add entries, export | Synthetic frontend reconstruction |
| `/apps/lubricant-inventory/` | Browse synthetic oil/inventory/transaction records and exports | Synthetic frontend reconstruction |
| `/apps/product-api-explorer/` | Fetch the public Fake Store API, filter, sort, search and inspect products | New interactive preview based on the original API use; clearly marked offline fallback |
| `/apps/tic-tac-toe/` | Play against minimax computer opponent | New recreation inspired by the public game repository |
| `/apps/rock-paper-scissors/` | Play rounds against a simulated opponent | New recreation inspired by the public game repository |

These are not copied/redeployed versions of their source repositories. All local dashboard changes use browser `localStorage` only. Original PHP/Laravel apps require a separately provisioned PHP runtime and demonstration database; see `DEPLOY_APLIKASI_ASLI.md`.

When you deploy an **actual working original app**, set its verified HTTPS URL under `liveUrl` in `public/assets/live-apps.js`. This reveals a **Real Deployment** action in the gallery and original-app button in the case study. Until then, no fake live-application URL is shown.

## Navigasi

1. Personal introduction and cinematic hero.
2. Professional Career Journey — Pertamina Lubricants → Asian Agri → Dharma Satya Nusantara; **Merch – Specialist is omitted**.
3. Technical capabilities.
4. Project Universe with eight detailed case studies and wormhole animation.
5. **Web Applications** — launch six functional clickable demonstrations or enter `/live-apps/`.
6. **Model Playground** — `/playground/` with TF-IDF over sample texts, browser segmentation thresholding, image characteristics, and hypothetical basketball probability.
7. Contact and professional links.

**Caution:** model-playground browser algorithms are **not** genuine inference from the source-repository's trained YOLO/U-Net/IndoBERT/Keras weights. The optional FastAPI backend in `backend/` needs actual model files and a separate host. It is not published automatically.

## Run locally (Windows PowerShell)

```powershell
cd "C:\Projects\cosmic-portfolio"
py -m http.server 3000 --directory public
```

Browse:
- `http://localhost:3000/`
- `http://localhost:3000/live-apps/`
- `http://localhost:3000/apps/drone-operations/`
- `http://localhost:3000/playground/`

All HTML/JS/CSS for the website and demos is in `public/` so no npm, Composer, PHP, database or GPU is needed to run **the previews**.

## Test

```powershell
py -m unittest discover -s tests -v
```

The test suite checks original sections and 8 case studies, six app routes, linked assets, rendering structure, demo code paths and secure same-origin iframe deployment configuration. **Automated structural tests are not a replacement for visual/manual browser QA**, which must be done before production.

## GitHub & Vercel

1. Create a **new, empty** repository on GitHub, e.g. `https://github.com/R3tarb0y/cosmic-portfolio` (this URL does not become available until you create it).
2. From the extracted project root:

```powershell
git init
git add .
git commit -m "feat: cosmic portfolio v4 with live applications"
git branch -M main
git remote add origin https://github.com/R3tarb0y/cosmic-portfolio.git
git push -u origin main
```

If there is already a Git remote, inspect it with `git remote -v` rather than blindly running `git remote add origin`.

3. Open <https://vercel.com/new>, import the repository, choose **Other** framework, **root `./`**, **skip Build Command**, **Output Directory `public`**. `vercel.json` already sets `outputDirectory: public`.
4. Deploy, inspect the real URL, check `/`, `/live-apps/`, individual app routes, `/projects/`, and `/playground/`.
5. After deployment, configure a sitemap from the *actual* origin:

```powershell
py configure_domain.py https://YOUR-REAL-DEPLOYMENT.vercel.app
git add .
git commit -m "chore: set deployment origin"
git push
```

Vercel redeploys on Git push once connected. This ZIP is not itself a published Vercel site; no app was deployed to your account automatically.

## Files

```text
cosmic-portfolio/
├── public/
│   ├── index.html                         # profile → career → projects → web apps → model lab
│   ├── projects/*/index.html              # 8 project case studies, embeds where applicable
│   ├── live-apps/index.html               # application studio with iframe + viewport toggle
│   ├── apps/*/index.html                  # 6 browser-only usable web demonstrations
│   ├── playground/index.html              # four distinct ML/data browser experiments
│   └── assets/
│       ├── live-apps.js, live-center.js, live-apps.css
│       ├── demo-app.css, demo-dashboard.js
│       ├── mini-app.css, demo-products.js, demo-tic.js, demo-rps.js
│       ├── main.js, detail.js, projects.js, v4.css
│       └── ...
├── backend/                               # optional, separately hosted FastAPI ML model service
├── tests/test_live_apps.py
├── tests/test_smoke.py
├── career_data.json, update_career.py
├── configure_domain.py, build_pages.py
├── DEPLOY_APLIKASI_ASLI.md
├── PANDUAN_DEPLOY_INDONESIA.md
└── vercel.json
```

## Maintain responsibly

- Edit job roles and period in `career_data.json`, then `py update_career.py`. Do not make up employment dates.
- Edit project case studies in `public/assets/projects.js`, and project SEO templates in `build_pages.py` when modifying titles/slugs.
- Edit the six apps and attach real hosted app URLs in `public/assets/live-apps.js`. Keep verified project links, never invent or auto-guess actual deployment addresses.
- Never include internal data, employee details, credentials, real financial transactions, or private training sets.
- Portfolio 2D Canvas wormhole/space effects deliberately do not include copyright-protected Star Wars assets.
- Before going live, test desktop/mobile manually and check external-API handling, iframe/CSP headers, performance and reduced-motion accessibility.
