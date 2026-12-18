"""Optional stdlib-only generator. Run after editing assets/projects.js? By default pages are prebuilt.
For editing project metadata, update assets/projects.js AND regeneration list below, or copy an existing
projects/<slug>/index.html page and adjust data-project, title and meta description.
No generation needed for normal edits; this helper regenerates page shells.
"""
from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).resolve().parent / "public"
DATA = [
    ('visionseg-lab', 'VisionSeg Lab', 'A YOLO and U-Net image-segmentation research pipeline.'),
    ('semantic-search', 'Semantic Quran Search', 'TF-IDF and IndoBERT retrieval research.'),
    ('drone-operations', 'Drone Operations', 'Asset, stock, approval and budget management.'),
    ('procurement-platform', 'Procurement & Inventory', 'Laravel procurement and inventory management.'),
    ('lubricant-inventory', 'Lubricant Inventory', 'Oil and inventory management workflows.'),
    ('food-classifier', 'Indonesian Food Classifier', 'A Keras computer-vision experiment.'),
    ('basketball-prediction', 'Basketball Prediction Research', 'An IBL data science notebook study.'),
    ('product-api-explorer', 'Product API Explorer', 'A frontend REST API data explorer.'),
]
TEMPLATE = '''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta name="theme-color" content="#070b16"/>
<meta name="description" content="{description}"/>
<meta property="og:title" content="{name} — Reza Anisi"/><meta property="og:description" content="{description}"/>
<meta property="og:type" content="article"/><meta property="og:image" content="/assets/social-card.png"/>
<meta name="twitter:card" content="summary_large_image"/>
<title>{name} — Reza Anisi</title>
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg"/><link rel="stylesheet" href="/assets/styles.css"/>
<script type="module" src="/assets/detail.js"></script>
</head><body class="project-page" data-project="{slug}">
<a class="skip-link" href="#main">Skip to content</a>
<header class="topbar scrolled"><a class="brand" href="/" aria-label="Reza Anisi homepage"><span class="brand-mark">R<span>✦</span>A</span><span class="brand-copy">REZA ANISI<small>PORTFOLIO / 26</small></span></a><nav class="desktop-nav" aria-label="Primary navigation"><a href="/#profile">01 / Profile</a><a href="/#journey">02 / Journey</a><a href="/#projects">03 / Projects</a><a href="/live-apps/">04 / Live Apps ↗</a><a href="/playground/">05 / Model Lab ↗</a></nav><a class="top-contact" href="https://github.com/R3tarb0y" target="_blank" rel="noopener noreferrer">GITHUB <span>↗</span></a></header>
<main id="main"><div id="detail-root"></div><noscript><div class="section-wrap" style="padding-top:80px"><h1>{name}</h1><p>{description}</p><a class="button button-primary" href="https://github.com/R3tarb0y">Browse GitHub ↗</a></div></noscript></main>
<footer class="footer section-wrap"><a class="footer-brand" href="/">RA<span>✦</span></a><span>DESIGNED & BUILT WITH INTENTION. © <span id="year">2026</span></span><a href="/#projects">BACK TO THE UNIVERSE ↑</a></footer>
</body></html>
'''
for slug, title, description in DATA:
    directory = ROOT / 'projects' / slug
    directory.mkdir(parents=True, exist_ok=True)
    (directory / 'index.html').write_text(TEMPLATE.format(slug=escape(slug),name=escape(title),description=escape(description)), encoding='utf-8')
print(f'Generated {len(DATA)} project pages. After deploying, run configure_domain.py with the real URL.')
