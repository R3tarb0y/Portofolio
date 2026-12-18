const backup=[
{id:101,title:'Classic Canvas Backpack',price:69.9,category:'accessories',description:'Synthetic example product, used when the public API cannot be reached.',icon:'🎒'},
{id:102,title:'Lightweight Travel Jacket',price:89.5,category:'clothing',description:'Synthetic example product for the offline interactive gallery.',icon:'🧥'},
{id:103,title:'Minimalist Sports Watch',price:120,category:'electronics',description:'Synthetic example product for the offline interactive gallery.',icon:'⌚'},
{id:104,title:'Wireless Studio Headphones',price:145,category:'electronics',description:'Synthetic example product for the offline interactive gallery.',icon:'🎧'},
{id:105,title:'Everyday Trainers',price:58,category:'clothing',description:'Synthetic example product for the offline interactive gallery.',icon:'👟'},
{id:106,title:'Studio Desk Light',price:46,category:'home',description:'Synthetic example product for the offline interactive gallery.',icon:'💡'}
];
let items=[];const $=s=>document.querySelector(s);const safe=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function render(){const query=$('#query').value.toLowerCase(),category=$('#category').value,sort=$('#sort').value;let view=items.filter(p=>(p.title+' '+p.category).toLowerCase().includes(query)&&(category==='all'||p.category===category));if(sort==='ascending')view.sort((a,b)=>a.price-b.price);if(sort==='descending')view.sort((a,b)=>b.price-a.price);
 $('#products').innerHTML=view.length?view.map(p=>`<button class="product" type="button" data-id="${p.id}"><span class="product-image">${p.image?`<img loading="lazy" src="${safe(p.image)}" alt="">`:p.icon}</span><span class="product-content"><span class="product-category">${safe(p.category)}</span><h2>${safe(p.title)}</h2><strong class="price">$${Number(p.price).toFixed(2)}</strong></span></button>`).join(''):'<p>No results. Try another search or category.</p>';
 $('#products').querySelectorAll('[data-id]').forEach(b=>b.onclick=()=>show(items.find(p=>p.id===Number(b.dataset.id))));}
function show(p){if(!p)return;$('#modal-content').innerHTML=`<span class="product-category">${safe(p.category)}</span><h2 id="modal-title">${safe(p.title)}</h2><strong class="price">$${Number(p.price).toFixed(2)}</strong><p>${safe(p.description||'')}</p>`;$('#modal').hidden=false;$('#close-modal').focus()}
$('#close-modal').onclick=()=>$('#modal').hidden=true;$('#modal').onclick=e=>{if(e.target.id==='modal')$('#modal').hidden=true};document.addEventListener('keydown',e=>{if(e.key==='Escape')$('#modal').hidden=true});
for(const id of ['query','category','sort'])$('#'+id).addEventListener(id==='query'?'input':'change',render);
const controller=new AbortController();const timeout=setTimeout(()=>controller.abort(),4000);
try{const response=await fetch('https://fakestoreapi.com/products',{signal:controller.signal});if(!response.ok)throw new Error('API unavailable');const result=await response.json();if(!Array.isArray(result)||!result.length)throw new Error('No data');items=result.map(p=>({id:p.id,title:p.title,price:Number(p.price),category:p.category,image:p.image,description:p.description}));$('#load-state').textContent=`LIVE PUBLIC API · ${items.length} records fetched from fakestoreapi.com (availability depends on external service)`;}
catch{items=backup;$('#load-state').textContent='OFFLINE SAMPLE DATA · Public API could not be reached, showing clearly labeled synthetic examples.';}
finally{clearTimeout(timeout)}
const cats=[...new Set(items.map(p=>p.category))];cats.forEach(cat=>{const op=document.createElement('option');op.value=cat;op.textContent=cat;$('#category').append(op)});render();
