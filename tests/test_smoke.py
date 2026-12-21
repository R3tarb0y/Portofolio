"""Standard-library tests: run `py -m unittest discover -s tests -v` from site root."""
import json
import re
import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.request import urlopen

PROJECT = Path(__file__).resolve().parent.parent
ROOT = PROJECT / "public"

class Extract(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.scripts=[]
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'a' and 'href' in d: self.links.append(d['href'])
        if tag == 'script' and 'src' in d: self.scripts.append(d['src'])
        if tag == 'link' and d.get('rel') in ('stylesheet','icon','manifest'): self.scripts.append(d['href'])

class PortfolioSmokeTests(unittest.TestCase):
    def test_config_valid_json(self):
        for name in ['vercel.json','manifest.webmanifest']:
            self.assertIsInstance(json.loads(((PROJECT if name == 'vercel.json' else ROOT)/name).read_text(encoding='utf-8')), dict)
    def test_eight_projects_and_routes(self):
        source = (ROOT/'assets/projects.js').read_text(encoding='utf8')
        project_slugs = re.findall(r"slug: '([a-z0-9-]+)'", source)
        self.assertEqual(len(project_slugs),8)
        self.assertEqual(len(set(project_slugs)),8)
        self.assertEqual(set(project_slugs), {p.parent.name for p in (ROOT/'projects').glob('*/index.html')})
        self.assertEqual(project_slugs[:2], ['golden-eye', 'vera'])
        for repo in ('Golden-Eye-Reused', 'Vera'):
            self.assertIn('https://github.com/R3tarb0y/' + repo + "'", source)
        for slug in project_slugs:
            html = ROOT/'projects'/slug/'index.html'
            self.assertTrue(html.exists(),slug)
            self.assertIn(f'data-project="{slug}"', html.read_text(encoding='utf8'))
            self.assertIn('og:title',html.read_text(encoding='utf8'))
    def test_file_links(self):
        for html in [ROOT/'index.html',ROOT/'404.html',ROOT/'playground/index.html',*(ROOT/'projects').glob('*/index.html')]:
            parser = Extract();parser.feed(html.read_text(encoding='utf8'))
            for url in parser.scripts:
                if url.startswith('/'):
                    self.assertTrue((ROOT/url.lstrip('/')).exists(),(html.name,url))
            for url in parser.links:
                if url.startswith('/'):
                    path = url.split('#',1)[0].split('?',1)[0]
                    if path: self.assertTrue((ROOT/path.lstrip('/')).exists(),(html.name,url))
    def test_no_demo_fabrications(self):
        source=(ROOT/'assets/projects.js').read_text(encoding='utf8')
        self.assertEqual(source.count('demo: null'),8)
        self.assertEqual(source.count('https://github.com/R3tarb0y/'),8)
    def test_site_header(self):
        html=(ROOT/'index.html').read_text(encoding='utf8')
        for section in ['profile','journey','capabilities','projects','live-lab','contact','warp-overlay','warp-canvas']:
            self.assertIn(f'id="{section}"',html)


# Independent career checks intentionally appended as a second class.
class CareerJourneyTests(unittest.TestCase):
    def test_verified_roles_and_exclusion(self):
        data=json.loads((PROJECT/'career_data.json').read_text(encoding='utf-8'))
        roles=data['roles']
        self.assertEqual(len(roles),3)
        self.assertEqual([r['role'] for r in roles],[
            'Junior Web Developer',
            'Officer Business Intelligence Analyst',
            'AI Business Analyst',
        ])
        self.assertEqual([r['start'] for r in roles],['2023-09','2024-11','2026-02'])
        self.assertEqual([r['end'] for r in roles],['2024-02','2026-01',None])
        self.assertNotIn('merch',json.dumps(data).lower())
    def test_career_markup_is_present(self):
        data=json.loads((PROJECT/'career_data.json').read_text(encoding='utf-8'))
        html=(ROOT/'index.html').read_text(encoding='utf-8')
        self.assertEqual(html.count('data-career-stage='),len(data['roles']))
        self.assertEqual(html.count('data-career-stop='),len(data['roles']))
        self.assertIn('id="timeline-ship"',html)
        self.assertIn('href="/assets/career.css"',html)
        self.assertIn(data['linkedin'],html)
        for role in data['roles']:
            self.assertIn(role['company'],html)
            self.assertIn(role['date'],html)
        self.assertNotIn('Merch - Specialist',html)
    def test_career_generator_matches_html(self):
        import sys
        sys.path.insert(0,str(PROJECT))
        from update_career import render
        data=json.loads((PROJECT/'career_data.json').read_text(encoding='utf-8'))
        html=(ROOT/'index.html').read_text(encoding='utf-8')
        self.assertIn(render(data),html)
    def test_related_project_path(self):
        data=json.loads((PROJECT/'career_data.json').read_text(encoding='utf-8'))
        for role in data['roles']:
            slug=role.get('related_project')
            if slug:self.assertTrue((ROOT/'projects'/slug/'index.html').exists())

class InteractiveLabTests(unittest.TestCase):
    def test_profile_order_before_projects(self):
        html=(ROOT/'index.html').read_text(encoding='utf8')
        self.assertLess(html.index('id="profile"'),html.index('id="journey"'))
        self.assertLess(html.index('id="journey"'),html.index('id="capabilities"'))
        self.assertLess(html.index('id="capabilities"'),html.index('id="projects"'))
        self.assertIn('I work where', html)
        self.assertIn('MUHAMMAD REZA PUTRA ANISI',html)

    def test_four_browser_experiments(self):
        html=(ROOT/'playground/index.html').read_text(encoding='utf8')
        for name in ['search','segmentation','food','basketball']:
            self.assertIn(f'data-panel="{name}"',html)
            self.assertIn(f'data-lab="{name}"',html)
            self.assertIn("playground: '" + name + "'", (ROOT/'assets/projects.js').read_text(encoding='utf8'))
        for name in ['playground.js','playground.css','v3.css']:
            self.assertTrue((ROOT/'assets'/name).exists())
        self.assertIn('not the trained YOLO',html)

    def test_live_backend_is_separate(self):
        self.assertTrue((PROJECT/'backend/app.py').exists())
        self.assertNotIn('backend/',str(ROOT.resolve()))
        data=(PROJECT/'backend/app.py').read_text(encoding='utf8')
        self.assertIn('require_capability',data)
        self.assertIn('model artifacts not configured',data)

if __name__ == "__main__": unittest.main()
