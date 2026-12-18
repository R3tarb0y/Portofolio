import { liveApps, getApp } from './live-apps.js';
const $ = s => document.querySelector(s);
const list = $('#app-list'), frame = $('#app-frame');
let current;
function choose(id,replace=false){
 const a=getApp(id)||liveApps[0];current=a;
 list.querySelectorAll('[data-app]').forEach(el=>{const selected=el.dataset.app===a.id;el.classList.toggle('active',selected);el.setAttribute('aria-current',selected?'true':'false');});
 $('#current-title').textContent=a.title;$('#current-short').textContent=a.short;$('#stage-url').textContent=a.liveUrl ? new URL(a.liveUrl).host : `portfolio${a.path}`;
 $('#current-source').href=a.source;$('#current-detail').hidden=!a.project;if(a.project)$('#current-detail').href=`/projects/${a.project}/`;
 $('#current-live').hidden=!a.liveUrl;if(a.liveUrl)$('#current-live').href=a.liveUrl;
 $('#external-app').href=a.path;frame.title=`Interactive preview: ${a.title}`;frame.src=a.path;
 $('#current-live').textContent = 'LAUNCH ORIGINAL WEBSITE ↗';
 $('#preview-disclosure').textContent=a.liveUrl ? 'The original separately hosted website is available via LAUNCH ORIGINAL WEBSITE. Embedded window below remains a synthetic-data preview so it works even if the real server blocks external frames.' : a.kind==='interactive-recreation'?'Playable recreation inspired by the corresponding public repository. It is not a copy of the original application. Runs fully in the browser.':'Functional frontend preview inspired by features identified in the public repository. It is not the original Laravel/PHP server, and uses sample or public data only.';
 const u=new URL(window.location);u.searchParams.set('app',a.id);(replace?history.replaceState:history.pushState).call(history,null,'',u);
}
list.innerHTML=liveApps.map((a,i)=>`<button type="button" class="app-selector" data-app="${a.id}" aria-current="false"><span class="app-num">0${i+1}</span><span class="app-symbol" style="color:${a.accent}">${a.mark}</span><span class="app-copy"><strong>${a.title}</strong><small>${a.tag}</small></span><span class="app-chevron">↗</span></button>`).join('');
list.addEventListener('click',event=>{const button=event.target.closest('[data-app]');if(button)choose(button.dataset.app);});
$('#restart-app').addEventListener('click',()=>{frame.src=current.path;});
const shell=$('#preview-shell');
document.querySelectorAll('[data-size]').forEach(button=>button.addEventListener('click',()=>{
 const mobile=button.dataset.size==='mobile';shell.classList.toggle('mobile-frame',mobile);
 document.querySelectorAll('[data-size]').forEach(b=>{const active=b===button;b.classList.toggle('selected',active);b.setAttribute('aria-pressed',String(active));});
}));
window.addEventListener('popstate',()=>choose(new URLSearchParams(location.search).get('app'),true));
choose(new URLSearchParams(location.search).get('app'),true);
