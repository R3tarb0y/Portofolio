"""Update the Career Journey static HTML using career_data.json. No dependencies."""
from html import escape
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'career_data.json'
PAGE = ROOT / 'public' / 'index.html'
START = '<!-- CAREER-JOURNEY:START -->'
END = '<!-- CAREER-JOURNEY:END -->'


def safe(value):
    return escape(str(value), quote=True)


def render(data):
    roles = data['roles']
    assert len(roles) >= 1, 'At least one role is required'
    assert len({r['id'] for r in roles}) == len(roles), 'Duplicate career role IDs'
    assert all(re.fullmatch(r'[a-z0-9-]+', r['id']) for r in roles)
    assert roles == sorted(roles, key=lambda r: r['start']), 'Roles must be oldest to newest'
    assert all(r['end'] is None or r['start'] <= r['end'] for r in roles)
    assert sum(r['end'] is None for r in roles) <= 1

    out = ['  <div class="career-flightplan reveal" aria-label="Career milestones">',
           f'    <div class="career-flightplan-head"><span>FLIGHT PATH / {safe(roles[0]["start"][:4])} — NOW</span><span>{len(roles):02d} PROFESSIONAL CHAPTERS</span></div>',
           '    <nav class="career-stops" aria-label="Jump to a career chapter">']
    for r in roles:
        out += [f'      <a class="career-stop" href="#career-{safe(r["id"])}" data-career-stop="{safe(r["id"])}">',
                f'        <span class="career-stop-no">{safe(r["number"])} <i aria-hidden="true">✦</i></span>',
                f'        <strong>{safe(r["company_short"])}</strong>',
                f'        <small>{safe(r["start"][:4])} <span aria-hidden="true">↗</span></small>',
                '      </a>']
    out += ['    </nav>', '  </div>',
            '  <div class="timeline career-timeline" id="timeline">',
            '    <div class="timeline-rail" aria-hidden="true"><div class="timeline-progress" id="timeline-progress"></div><span id="timeline-ship" class="timeline-ship">✦</span></div>']
    for r in roles:
        is_current = r['end'] is None
        badge = '<span class="career-current"><i></i> CURRENT ROLE</span>' if is_current else ''
        out += [f'    <article class="chapter career-chapter reveal" id="career-{safe(r["id"])}" data-career-stage="{safe(r["id"])}">',
                '      <div class="chapter-number">',
                f'        <span class="career-period">{safe(r["date"])}</span>',
                f'        <span class="career-place">{safe(r["city"])}</span>',
                '      </div>',
                '      <div class="chapter-content">',
                f'        <div class="career-eyebrow"><span>CHAPTER {safe(r["number"])} / {safe(r["stage"])}</span>{badge}</div>',
                f'        <h3>{safe(r["title_intro"])} <em>{safe(r["title_emphasis"])}</em></h3>',
                f'        <div class="career-company"><span class="career-company-symbol" aria-hidden="true">✳</span> {safe(r["company"])}</div>',
                f'        <p>{safe(r["description"])}</p>',
                '        <div class="chapter-tags">',
                *(f'          <span>{safe(t)}</span>' for t in r['tags']),
                '        </div>']
        if r.get('related_project'):
            slug = r['related_project']
            assert re.fullmatch(r'[a-z0-9-]+', slug)
            out += [f'        <a class="career-project-link" data-project-link data-project-name="{safe(r["company_short"])} PROJECT" href="/projects/{safe(slug)}/">{safe(r["related_label"])} <span aria-hidden="true">↗</span></a>']
        out += ['      </div>', '    </article>']
    out += ['  </div>',
            '  <div class="career-footnote reveal"><span class="career-end-orbit" aria-hidden="true">✧</span>',
            '    <p>A journey from web development to business intelligence and applied AI. More milestones and results will be added as the story evolves.</p>',
            f'    <a href="{safe(data["linkedin"])}" target="_blank" rel="noopener noreferrer">EXPLORE MY LINKEDIN <span aria-hidden="true">↗</span></a>',
            '  </div>']
    return '\n'.join(out)


def main():
    data = json.loads(SOURCE.read_text(encoding='utf-8'))
    html = PAGE.read_text(encoding='utf-8')
    assert html.count(START) == 1 and html.count(END) == 1, 'Missing career section markers'
    start = html.index(START) + len(START)
    end = html.index(END)
    html = html[:start] + '\n' + render(data) + '\n    ' + html[end:]
    PAGE.write_text(html, encoding='utf-8')
    print(f'Updated career timeline with {len(data["roles"])} roles in {PAGE}')


if __name__ == '__main__':
    main()
