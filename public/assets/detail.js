import { projects, findProject, projectUrl } from './projects.js';
import { getApp } from './live-apps.js';

const slug = document.body.dataset.project;
const project = findProject(slug);
const escapeHtml = value => String(value).replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
if (!project) location.replace('/#projects');
else render(project);

function render(p) {
  const index = projects.findIndex(x => x.slug === p.slug);
  const next = projects[(index+1)%projects.length];
  const webApp = getApp(p.slug);
  const demoLink = webApp ? `/live-apps/?app=${encodeURIComponent(webApp.id)}` : null;
  const outlet = document.querySelector('#detail-root');
  outlet.innerHTML = `
    <div class="detail section-wrap fade-in">
      <a href="/#projects" class="detail-back"><span>←</span> BACK TO PROJECT UNIVERSE</a>
      <div class="detail-hero" data-theme="${escapeHtml(p.theme)}">
        <div><div class="eyebrow"><span class="pulse-dot"></span> MISSION ${escapeHtml(p.number)} / ${escapeHtml(p.kicker)}</div>
          <h1>${escapeHtml(p.name)}<em>.</em></h1>
          <p class="detail-sub">${escapeHtml(p.tagline)} ${escapeHtml(p.intro)}</p>
          <div class="detail-actions"><a href="${escapeHtml(p.github)}" class="button button-primary" target="_blank" rel="noopener noreferrer">VIEW SOURCE CODE <span>↗</span></a>${webApp ? `<a href="${escapeHtml(demoLink)}" class="button button-outline">TRY CLICKABLE PREVIEW ↗</a>${webApp.liveUrl ? `<a href="${escapeHtml(webApp.liveUrl)}" class="button button-outline" target="_blank" rel="noopener noreferrer">LAUNCH ORIGINAL WEBSITE ↗</a>` : ``}` : (p.demo ? `<a href="${escapeHtml(p.demo)}" class="button button-outline" target="_blank" rel="noopener noreferrer">OPEN DEPLOYED APP ↗</a>` : `<span class="detail-no-demo">TRAINED / SERVER DEMO NOT PUBLISHED</span>`)}${p.playground ? `<a href="/playground/?lab=${encodeURIComponent(p.playground)}" class="button button-outline">TRY MODEL PLAYGROUND ↗</a>` : ``}</div>
        </div>
        <div class="detail-visual" aria-hidden="true"><div class="detail-planet"></div><div class="detail-ring"></div><div class="detail-ring two"></div><span class="detail-sigil">${escapeHtml(p.symbol)}</span></div>
      </div>
      ${webApp ? `<section class="detail-live-panel"><div class="detail-live-head"><div><span>LIVE APPLICATION / INTERACTIVE PREVIEW</span><h2>Explore the interface.</h2><p>A working browser-side reconstruction based on public repository features. It uses sample data; the original Laravel backend is not deployed here.</p></div><div class="detail-live-cta"><a href="${escapeHtml(demoLink)}" class="button button-primary">OPEN FULL STUDIO ↗</a><a href="${escapeHtml(webApp.path)}" target="_blank" rel="noopener noreferrer" class="button button-outline">OPEN PREVIEW ↗</a></div></div><div class="detail-live-window"><div class="detail-live-chrome"><i></i><i></i><i></i><span>PREVIEW / ${escapeHtml(webApp.title)}</span></div><iframe loading="lazy" title="Interactive ${escapeHtml(webApp.title)} preview" src="${escapeHtml(webApp.path)}"></iframe></div><p class="detail-live-disclaimer">INTERACTIVE RECONSTRUCTION · NO COMPANY OR PRODUCTION DATA · CHANGES REMAIN IN YOUR BROWSER</p></section>` : ``}
      <div class="detail-stats">${p.highlights.map(h=>`<div><strong>${escapeHtml(h.value)}</strong><small>${escapeHtml(h.label)}</small></div>`).join('')}</div>
      <div class="detail-content"><aside class="detail-side"><div class="section-kicker"><span class="section-number">${escapeHtml(p.number)}</span><span>MISSION DOSSIER</span></div><p>The engineering story behind this project, based on its public repository.</p><div class="stack-list">${p.stack.map(t=>`<span>${escapeHtml(t)}</span>`).join('')}</div></aside>
      <div class="detail-main">
        <section class="detail-block"><h2>The challenge</h2><p>${escapeHtml(p.problem)}</p></section>
        <section class="detail-block"><h2>The approach</h2><p>${escapeHtml(p.solution)}</p></section>
        <section class="detail-block"><h2>What was built</h2><ul class="feature-list">${p.features.map(feature=>`<li>${escapeHtml(feature)}</li>`).join('')}</ul></section>
        <section class="detail-block"><h2>Notes & context</h2><div class="detail-note">${escapeHtml(p.note)}</div></section>
      </div></div>
      <div class="next-mission"><a href="${projectUrl(next)}"><div><small>NEXT DESTINATION / ${escapeHtml(next.number)}</small><h2>${escapeHtml(next.name)}</h2></div><span class="next-arrow" aria-hidden="true">↗</span></a></div>
    </div>`;
  document.querySelector('#year').textContent = String(new Date().getFullYear());
}
