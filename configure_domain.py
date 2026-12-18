"""Run AFTER receiving the actual Vercel or custom domain: py configure_domain.py https://yourdomain.com"""
from pathlib import Path
from urllib.parse import urlparse
from html import escape
import sys

ROOT = Path(__file__).resolve().parent / "public"
if len(sys.argv) != 2:
    raise SystemExit('Usage: py configure_domain.py https://yourdomain.vercel.app')
url = sys.argv[1].strip().rstrip('/')
parsed = urlparse(url)
if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password or parsed.path or parsed.query or parsed.fragment:
    raise SystemExit('Provide only your HTTPS site origin, e.g. https://cosmic-portfolio.vercel.app')
urls = ['/', '/playground/', '/live-apps/'] + [f'/apps/{d.name}/' for d in sorted((ROOT / 'apps').iterdir()) if d.is_dir() and (d / 'index.html').exists()] + [f'/projects/{d.name}/' for d in sorted((ROOT / 'projects').iterdir()) if d.is_dir() and (d / 'index.html').exists()]
xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{escape(url + route)}</loc></url>\n' for route in urls) + '</urlset>\n'
(ROOT / 'sitemap.xml').write_text(xml, encoding='utf8')
(ROOT / 'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+url+'/sitemap.xml\n', encoding='utf8')
print(f'Configured {len(urls)} sitemap URLs for {url}. Commit and push the changes.')
