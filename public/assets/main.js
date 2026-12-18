import { projects, projectUrl } from './projects.js';
import { liveApps } from './live-apps.js';

const $ = selector => document.querySelector(selector);
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
const coarsePointer = window.matchMedia('(pointer: coarse)');
const escapeHtml = value => String(value).replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));

function initChrome() {
  const topbar = $('#topbar');
  const menu = $('#mobile-menu');
  const toggle = $('#menu-toggle');
  const setScroll = () => topbar?.classList.toggle('scrolled', window.scrollY > 22);
  window.addEventListener('scroll', setScroll, { passive: true });
  setScroll();
  toggle?.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') === 'true';
    toggle.setAttribute('aria-expanded', String(!open));
    toggle.setAttribute('aria-label', open ? 'Open navigation' : 'Close navigation');
    menu.hidden = open;
  });
  menu?.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
    menu.hidden = true;
    toggle?.setAttribute('aria-expanded', 'false');
    toggle?.setAttribute('aria-label', 'Open navigation');
  }));
  $('#year').textContent = String(new Date().getFullYear());
}

function initStars() {
  const canvas = $('#space-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d', { alpha: true });
  if (!ctx) return;
  let width = 0, height = 0, stars = [], raf = 0, active = true;
  const count = reduceMotion.matches ? 115 : coarsePointer.matches ? 115 : 245;
  const makeStar = () => ({ x: Math.random() * width, y: Math.random() * height, r: Math.random() * 1.1 + .15, alpha: Math.random() * .65 + .13, drift: Math.random() * .17 + .015, phase: Math.random() * Math.PI * 2 });
  function resize() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    width = innerWidth; height = innerHeight;
    canvas.width = Math.max(1, Math.round(width * dpr)); canvas.height = Math.max(1, Math.round(height * dpr));
    ctx.setTransform(dpr,0,0,dpr,0,0);
    stars = Array.from({ length: count }, makeStar);
    if (reduceMotion.matches) render(0);
  }
  function render(time) {
    ctx.clearRect(0,0,width,height);
    for (const star of stars) {
      const twinkle = reduceMotion.matches ? 1 : .68 + Math.sin(time * .0013 + star.phase) * .32;
      ctx.fillStyle = `rgba(166,212,255,${(star.alpha * twinkle).toFixed(3)})`;
      ctx.beginPath(); ctx.arc(star.x, star.y, star.r, 0, Math.PI * 2); ctx.fill();
      if (!reduceMotion.matches) {star.y += star.drift; if (star.y > height + 2) { star.y = -2; star.x = Math.random() * width; }}
    }
    if (active && !reduceMotion.matches) raf = requestAnimationFrame(render);
  }
  document.addEventListener('visibilitychange', () => {
    active = !document.hidden;
    cancelAnimationFrame(raf);
    if (active && !reduceMotion.matches) raf = requestAnimationFrame(render);
  });
  window.addEventListener('resize', resize, { passive:true });
  resize();
  if (!reduceMotion.matches) raf = requestAnimationFrame(render);
}

function revealElements() {
  const els = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window) || reduceMotion.matches) {
    els.forEach(el => el.classList.add('is-visible')); return;
  }
  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (entry.isIntersecting) { entry.target.classList.add('is-visible'); observer.unobserve(entry.target); }
    }
  }, { rootMargin: '0px 0px -45px 0px', threshold: .06 });
  els.forEach(el => observer.observe(el));
  const chapters = document.querySelectorAll('.chapter');
  const chapterObserver = new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting) e.target.classList.add('is-visible');
  }), { threshold: .13 });
  chapters.forEach(el => chapterObserver.observe(el));
}

function initTimeline() {
  const timeline = $('#timeline'); const progress = $('#timeline-progress');
  if (!timeline || !progress) return;
  const ship = $('#timeline-ship');
  const chapters = [...document.querySelectorAll('[data-career-stage]')];
  const stops = [...document.querySelectorAll('[data-career-stop]')];
  let scheduled = false;
  const update = () => {
    const box = timeline.getBoundingClientRect();
    const distance = Math.max(1, box.height - 155);
    const pos = Math.max(0, Math.min(1, (innerHeight * .60 - box.top) / distance));
    progress.style.height = `${pos * 100}%`;
    if (ship) ship.style.top = `${pos * 100}%`;
    let selected = chapters[0]?.dataset.careerStage;
    for (const chapter of chapters) {
      if (chapter.getBoundingClientRect().top < innerHeight * .60) selected = chapter.dataset.careerStage;
    }
    for (const stop of stops) {
      const active = stop.dataset.careerStop === selected;
      stop.classList.toggle('active', active);
      if (active) stop.setAttribute('aria-current', 'step');
      else stop.removeAttribute('aria-current');
    }
    scheduled = false;
  };
  window.addEventListener('scroll', () => { if (!scheduled) { scheduled = true; requestAnimationFrame(update); } }, {passive:true});
  window.addEventListener('resize', update, {passive:true});
  update();
}

function cardMarkup(project) {
  return `<article class="project-card" data-theme="${escapeHtml(project.theme)}" data-category="${escapeHtml(project.type)}">
    <div class="project-top"><span>MISSION / ${escapeHtml(project.number)}</span><i>R3 · ${escapeHtml(project.type.toUpperCase())}</i></div>
    <div class="project-visual" aria-hidden="true"><div class="project-planet"></div><div class="project-orbit"></div><div class="project-orbit second"></div><div class="project-symbol">${escapeHtml(project.symbol)}</div></div>
    <div class="project-kicker">${escapeHtml(project.kicker)}</div>
    <h3>${escapeHtml(project.name)}</h3><p class="project-description">${escapeHtml(project.short)}</p>
    <div class="project-bottom"><span>VIEW CASE STUDY</span><span>ENTER WORLD ↗</span></div>
    <a class="project-card-link" data-project-link data-project-name="${escapeHtml(project.name)}" href="${projectUrl(project)}" aria-label="Enter project: ${escapeHtml(project.name)}"></a>
  </article>`;
}

function initProjects() {
  const grid = $('#project-grid');
  if (!grid) return;
  const filters = [...document.querySelectorAll('.filter')];
  $('#count-all').textContent = String(projects.length).padStart(2,'0');
  function render(filter='all') {
    const shown = filter === 'all' ? projects : projects.filter(p => p.type === filter);
    grid.innerHTML = shown.map(cardMarkup).join('');
    for (const link of grid.querySelectorAll('[data-project-link]')) {
      link.addEventListener('click', navigateWithWarp);
    }
  }
  filters.forEach(filter => filter.addEventListener('click', () => {
    filters.forEach(item => {const active = item === filter;item.classList.toggle('active', active);item.setAttribute('aria-pressed', String(active));});
    render(filter.dataset.filter);
  }));
  render();
  document.querySelectorAll('.career-project-link[data-project-link]').forEach(link => link.addEventListener('click', navigateWithWarp));
}

function initWebApps() {
  const grid = $('#web-app-grid'); if (!grid) return;
  grid.innerHTML = liveApps.map((app, i) => `<a class="web-demo-card reveal is-visible" href="/live-apps/?app=${encodeURIComponent(app.id)}" data-project-link data-project-name="${escapeHtml(app.title)}"><div class="web-card-meta"><span>0${i+1} / ${escapeHtml(app.tag)}</span><span>↗</span></div><div class="web-card-symbol" style="--web-accent:${escapeHtml(app.accent)}">${escapeHtml(app.mark)}</div><h3>${escapeHtml(app.title)}</h3><p>${escapeHtml(app.short)}</p><div class="web-card-foot"><span>${app.liveUrl ? 'ORIGINAL APP LINKED' : 'INTERACTIVE PREVIEW'}</span><strong>EXPLORE ↗</strong></div></a>`).join('');
  grid.querySelectorAll('[data-project-link]').forEach(link => link.addEventListener('click', navigateWithWarp));
}

let navigating = false;
function navigateWithWarp(event) {
  if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  if (navigating) { event.preventDefault(); return; }
  const destination = event.currentTarget.href;
  if (!destination) return;
  event.preventDefault();
  if (reduceMotion.matches) { location.assign(destination); return; }
  navigating = true;
  const target = event.currentTarget.dataset.projectName || 'NEW WORLD';
  const overlay = $('#warp-overlay');
  if (!overlay) { location.assign(destination); return; }
  const targetLabel = $('#warp-target');
  if (targetLabel) targetLabel.textContent = `DESTINATION LOCKED // ${target.toUpperCase()}`;
  overlay.hidden = false;
  document.body.classList.add('is-warping');
  startWarpCanvas($('#warp-canvas'));
  window.setTimeout(() => location.assign(destination), 1750);
}

function startWarpCanvas(canvas) {
  const context = canvas?.getContext('2d');
  if (!context) return;
  let w, h, stars, start = performance.now();
  function resize() {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    w = innerWidth; h = innerHeight;
    canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
    context.setTransform(dpr,0,0,dpr,0,0);
    stars = Array.from({length:coarsePointer.matches ? 270 : 550}, () => ({angle:Math.random()*Math.PI*2, radius:Math.pow(Math.random(),.5)*Math.max(w,h)*.42 + 4, z:Math.random()*.96+.04, hue:Math.random()>.76?270:190}));
  }
  function frame(now) {
    const elapsed = now - start;
    if (elapsed > 1800 || document.hidden) return;
    context.fillStyle = 'rgba(1,3,14,.49)';context.fillRect(0,0,w,h);
    const cx = w*.5, cy = h*.43;
    const speed = .010 + Math.min(1,elapsed/850)*.055;
    for (const s of stars) {
      s.z -= speed;
      if (s.z < .03) s.z = .96;
      const f = 1/(s.z+.2), pf = 1/(s.z+speed+.2);
      const x = cx + Math.cos(s.angle)*s.radius*f;
      const y = cy + Math.sin(s.angle)*s.radius*f*.76;
      const px = cx + Math.cos(s.angle)*s.radius*pf;
      const py = cy + Math.sin(s.angle)*s.radius*pf*.76;
      const a = Math.min(.95,(1-s.z)*.85+.2);
      context.strokeStyle = s.hue === 190 ? `rgba(114,237,255,${a})` : `rgba(178,140,255,${a*.68})`;
      context.lineWidth = Math.max(.65,(1-s.z)*2);
      context.beginPath();context.moveTo(px,py);context.lineTo(x,y);context.stroke();
    }
    const ringCount = 14;
    for(let i=0;i<ringCount;i++){
      const phase=(i/ringCount+elapsed*.00055)%1;
      const radius=Math.pow(phase,2.6)*Math.max(w,h)*.8 + 10;
      context.beginPath(); context.ellipse(cx,cy,radius,radius*.65,0,0,Math.PI*2);
      context.strokeStyle = `rgba(${i%3===0?'174,137,255':'95,215,250'},${Math.min(.4,phase*.48)})`;
      context.lineWidth = Math.max(.6,phase*3);context.stroke();
    }
    if (elapsed>1050) { const a=Math.min(.34,(elapsed-1050)/200*.34);context.fillStyle=`rgba(188,237,255,${a})`;context.fillRect(0,0,w,h); }
    requestAnimationFrame(frame);
  }
  resize();
  requestAnimationFrame(frame);
}

function initHeroParallax() {
  const hero = $('.hero-art');
  if (!hero || coarsePointer.matches || reduceMotion.matches) return;
  let next = 0;
  window.addEventListener('pointermove', event => {
    cancelAnimationFrame(next);
    next = requestAnimationFrame(() => {
      const dx=(event.clientX / innerWidth-.5)*11;
      const dy=(event.clientY / innerHeight-.5)*10;
      hero.style.translate = `${dx}px ${dy}px`;
    });
  },{passive:true});
}

initChrome();initStars();initProjects();initWebApps();revealElements();initTimeline();initHeroParallax();

window.addEventListener('pageshow', event => {
  if (event.persisted) {
    navigating = false;
    const overlay = $('#warp-overlay'); if (overlay) overlay.hidden = true;
    document.body.classList.remove('is-warping');
  }
});
