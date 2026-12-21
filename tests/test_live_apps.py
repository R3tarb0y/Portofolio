"""Independent regression checks for four frontend web demonstrations."""
import json
import re
import unittest
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'public'
SLUGS = ['drone-operations', 'product-api-explorer', 'tic-tac-toe', 'rock-paper-scissors']

class CheckAssets(HTMLParser):
    def __init__(self): super().__init__(); self.refs=[]
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if tag == 'script' and 'src' in d: self.refs.append(d['src'])
        if tag == 'link' and d.get('rel') in ('stylesheet','icon'): self.refs.append(d['href'])

class LiveAppTests(unittest.TestCase):
    def test_four_live_preview_routes_exist(self):
        data=(PUBLIC/'assets/live-apps.js').read_text(encoding='utf8')
        self.assertEqual(set(SLUGS), {p.parent.name for p in (PUBLIC/'apps').glob('*/index.html')})
        for slug in SLUGS:
            self.assertIn(f"id:'{slug}'",data)
            self.assertTrue((PUBLIC/'apps'/slug/'index.html').exists())
        self.assertEqual(data.count('liveUrl:appDeployments['),4, 'Each original app URL must use verified deployment config')
        self.assertEqual(data.count('https://github.com/R3tarb0y/'),4)

    def test_files_referenced_by_each_page(self):
        pages=[PUBLIC/'live-apps/index.html',*(PUBLIC/'apps').glob('*/index.html')]
        for html in pages:
            parser=CheckAssets();parser.feed(html.read_text(encoding='utf8'))
            for path in parser.refs:
                if path.startswith('/'):
                    self.assertTrue((PUBLIC/path.lstrip('/')).exists(),(html,path))

    def test_live_gallery_and_model_playground_are_distinct(self):
        html=(PUBLIC/'index.html').read_text(encoding='utf8')
        self.assertTrue(html.index('id="profile"')<html.index('id="journey"')<html.index('id="projects"')<html.index('id="web-apps"')<html.index('id="live-lab"'))
        self.assertIn('id="web-app-grid"',html)
        self.assertIn('href="/live-apps/"',html)
        studio=(PUBLIC/'live-apps/index.html').read_text(encoding='utf8')
        self.assertIn('id="app-frame"',studio)
        self.assertIn('data-size="mobile"',studio)
        self.assertIn('not the original PHP/database servers',studio)

    def test_preview_interactivity_is_implemented(self):
        script=(PUBLIC/'assets/demo-dashboard.js').read_text(encoding='utf8')
        for phrase in ['localStorage','data-add','data-export','data-action','data-reset','entry-form']:
            self.assertIn(phrase,script)
        products=(PUBLIC/'assets/demo-products.js').read_text(encoding='utf8')
        for phrase in ['fakestoreapi.com','OFFLINE SAMPLE DATA','sort','category']:
            self.assertIn(phrase,products)
        tic=(PUBLIC/'assets/demo-tic.js').read_text(encoding='utf8')
        self.assertIn('minimax',tic)
        rps=(PUBLIC/'assets/demo-rps.js').read_text(encoding='utf8')
        self.assertIn('Math.random()',rps)

    def test_secure_and_explicit_website_configuration(self):
        cfg=json.loads((ROOT/'vercel.json').read_text(encoding='utf8'))
        self.assertEqual(cfg['outputDirectory'],'public')
        headers={h['key']:h['value'] for h in cfg['headers'][0]['headers']}
        self.assertEqual(headers['X-Frame-Options'],'SAMEORIGIN')
        self.assertEqual(headers['Content-Security-Policy'],"frame-ancestors 'self'")

    def test_case_studies_embed_only_web_projects(self):
        detail=(PUBLIC/'assets/detail.js').read_text(encoding='utf8')
        self.assertIn('const webApp = getApp(p.slug)',detail)
        self.assertIn('detail-live-window',detail)
        self.assertIn('TRY CLICKABLE PREVIEW',detail)
        self.assertIn('TRY MODEL PLAYGROUND',detail)

if __name__ == '__main__': unittest.main()