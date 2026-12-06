// Approved illustrative Donut design, shared with Pie where its product contract permits.
function renderRoundPreview(f,box,index){
 if(data.visual==='pie')return renderPiePreview(f,box,index);
 const kinds=['donut','drill','slice-backgrounds','slice-icons','slice-change','donut-half','donut-3d'];
 if(!['donut','pie'].includes(data.visual)||!kinds.includes(f.preview))return false;
 const pie=data.visual==='pie',kind=f.preview,pv=data.preview_data;
 const source=pv.rows||[{label:'Hardware',value:50},{label:'Software',value:30},{label:'Services',value:20}];
 const total=source.reduce((n,r)=>n+r.value,0),colors=['a','b','ref','low'];
 const rows=source.map((r,i)=>({name:r.label,value:r.value,share:total?r.value/total*100:0,color:colors[i%4],icon:['monitor','code-xml','settings','package'][i%4]}));
 const escText=s=>esc(s),short=s=>s.length>12?s.slice(0,11)+'…':s;
 const money=!pv.unit,value=v=>money?'$'+new Intl.NumberFormat('en',{maximumFractionDigits:1}).format(v)+'K':new Intl.NumberFormat('en',{notation:'compact',maximumFractionDigits:1}).format(v)+' '+pv.unit;
 const pct=v=>new Intl.NumberFormat('en',{maximumFractionDigits:1}).format(v)+'%';
 const point=(r,a)=>[180+r*Math.cos(a),123+r*Math.sin(a)];
 const text=(x,y,s,cls='',anchor='start')=>`<text x="${x}" y="${y}" class="${cls}" text-anchor="${anchor}">${escText(s)}</text>`;
 const annulus=(start,end,r,inner)=>{const a=point(r,start),b=point(r,end),large=end-start>Math.PI?1:0;if(!inner)return `M180,123 L${a} A${r},${r} 0 ${large},1 ${b} Z`;const c=point(inner,end),d=point(inner,start);return `M${a} A${r},${r} 0 ${large},1 ${b} L${c} A${inner},${inner} 0 ${large},0 ${d} Z`;};
 function draw(){
  const ds=rows,rad=kind==='drill'?66:74,hole=pie?0:kind==='donut'?51:43,id='fc-depth-'+index;
  let a=-Math.PI/2,s='',icons='';
  if(kind==='donut-half'){
   const pt=(r,a)=>[180+r*Math.cos(a),165+r*Math.sin(a)];let angle=-Math.PI;
   ds.forEach(d=>{const end=angle+d.share/100*Math.PI,gap=Math.min(.014,(end-angle)*.1);if(end>angle){const aa=pt(82,angle+gap),bb=pt(82,end-gap),cc=pt(49,end-gap),dd=pt(49,angle+gap);s+=`<path data-half-slice d="M${aa} A82,82 0 0,1 ${bb} L${cc} A49,49 0 0,0 ${dd} Z" fill="var(--fc-${d.color})"/>`;}angle=end;});
   const hp=[{x:91,y:102,anchor:'end',angle:-Math.PI*.75},{x:266,y:73,anchor:'start',angle:-Math.PI*.35},{x:278,y:158,anchor:'start',angle:-Math.PI*.1},{x:91,y:200,anchor:'end',angle:-Math.PI*.9}];
   ds.forEach((d,i)=>{const q=hp[i],p=pt(86,q.angle),label=value(d.value)+' · '+pct(d.share);s+=`<path class="fc-round-connector" d="M${p} L${q.anchor==='end'?q.x+5:q.x-5},${q.y-3}"/>`+text(q.x,q.y,short(d.name),'fc-round-name',q.anchor)+text(q.x,q.y+19,label.length<=14?label:pct(d.share),'fc-round-secondary',q.anchor);});
   box.innerHTML=`<svg viewBox="0 0 360 250" role="img" aria-label="Half Donut, no center KPI">${s}</svg>`;return;
  }
  if(kind==='donut-3d'){
   s+='<defs>'+ds.map(d=>`<radialGradient id="${id}-${d.color}" gradientUnits="userSpaceOnUse" cx="180" cy="123" r="74"><stop offset="55%" stop-color="color-mix(in srgb,var(--fc-${d.color}) 78%,var(--fc-fg))"/><stop offset="70%" stop-color="color-mix(in srgb,var(--fc-${d.color}) 90%,var(--fc-bg))"/><stop offset="100%" stop-color="color-mix(in srgb,var(--fc-${d.color}) 85%,var(--fc-fg))"/></radialGradient>`).join('')+'</defs><ellipse cx="180" cy="200" rx="68" ry="4" fill="var(--fc-fg)" opacity=".035"/>';
   for(let depth=5;depth>=1;depth--){let angle=-Math.PI/2;s+=`<g data-depth-layer="${depth}" transform="translate(0 ${6.15+depth}) scale(1 .95)">`;ds.forEach(d=>{const end=angle+d.share/100*Math.PI*2,gap=Math.min(.018,(end-angle)*.1);if(end>angle)s+=`<path d="${annulus(angle+gap,end-gap,rad,hole)}" fill="color-mix(in srgb,var(--fc-${d.color}) 72%,var(--fc-fg))"/>`;angle=end;});s+='</g>';}
  }
  ds.forEach((d,i)=>{const b=a+d.share/100*Math.PI*2,gap=Math.min(.018,(b-a)*.1);
   if(b>a){s+=`<path data-slice="${escText(d.name)}" ${kind==='donut-3d'?'transform="translate(0 6.15) scale(1 .95)"':''} d="${annulus(a+gap,b-gap,rad,hole)}" fill="${kind==='donut-3d'?'url(#'+id+'-'+d.color+')':'var(--fc-'+d.color+')'}" data-tooltip="${escText(d.name+': '+value(d.value)+'; '+pct(d.share))}"/>`;
    if(kind==='drill'){const aa=point(rad+3,a+gap),bb=point(rad+3,b-gap);s+=`<path data-drill-indicator d="M${aa} A${rad+3},${rad+3} 0 ${b-a>Math.PI?1:0},1 ${bb}" fill="none" stroke="var(--fc-${d.color})" stroke-width="1.7"/>`;}
    if(kind==='slice-icons'){const pos=point(pie?rad*.59:(rad+hole)/2,(a+b)/2);icons+=`<span class="fc-round-icon ${i>=1?'fc-light-slice':''}" style="left:${pos[0]/360*100}%;top:${pos[1]/250*100}%" aria-label="${escText(d.name)}"><i data-lucide="${d.icon}" aria-hidden="true"></i></span>`;}
   }a=b;
  });
  if(kind==='donut')s+=`<g data-center-kpi>${text(180,123,value(total),'fc-round-kpi','middle')}${text(180,143,pv.series_labels?.[0]||'Net sales','fc-round-kpi-label','middle')}</g>`;
  const positions=ds.length===3?[{x:264,y:115,anchor:'start',angle:0},{x:96,y:184,anchor:'end',angle:Math.PI*.78},{x:96,y:66,anchor:'end',angle:-Math.PI*.78}]:ds.map((d,i)=>({x:i<2?264:96,y:i%2?184:66,anchor:i<2?'start':'end',angle:i<2?(i%2?.7:-.7):i%2?Math.PI*.8:-Math.PI*.8}));
  ds.forEach((d,i)=>{const q=positions[i],anchor=point(rad+4,q.angle),end=q.anchor==='start'?q.x-6:q.x+6;
   if(kind==='slice-backgrounds')s+=`<rect data-label-background="${i}" rx="7" fill="var(--fc-soft)"/>`;
   s+=`<path class="fc-round-connector" d="M${anchor} L${end},${q.y-1}"/>`;
   const iconLabel=value(d.value)+' · '+pct(d.share),name=kind==='slice-icons'?(iconLabel.length<=14?iconLabel:pct(d.share)):short(d.name);
   s+=`<g data-category-name="${i}">${text(q.x,q.y-3,name,'fc-round-name',q.anchor)}</g>`;
   let line=value(d.value)+' · '+pct(d.share),yy=q.y+(kind==='slice-backgrounds'?22:15);
   if(kind==='slice-icons'){if(iconLabel.length>14)s+=text(q.x,q.y+16,short(value(d.value)),'fc-round-secondary',q.anchor);}
   else if(line.length<=14)s+=text(q.x,yy,line,'fc-round-secondary',q.anchor);
   else s+=text(q.x,yy,short(value(d.value)),'fc-round-secondary',q.anchor)+text(q.x,yy+17,pct(d.share),'fc-round-secondary',q.anchor);
   if(kind==='slice-change'){
    const ref=pv.reference_values?.[i];let label=['↑ +8%','↓ −4%','→ 0%'][i%3];
    if(ref!==undefined)label=ref===0?(d.value===0?'→ 0%':'No baseline'):(d.value>ref?'↑ +':d.value<ref?'↓ −':'→ ')+pct(Math.abs((d.value-ref)/ref*100));
    s+=text(q.x,yy+(line.length>14?39:21),label,'fc-round-change',q.anchor);
   }
  });
  box.innerHTML=`<svg viewBox="0 0 360 250" role="img" aria-label="${escText(f.title)}; illustrative data">${s}</svg>${icons}`;
  if(kind==='slice-backgrounds')box.querySelectorAll('[data-label-background]').forEach(r=>{const t=box.querySelector('[data-category-name="'+r.dataset.labelBackground+'"] text'),b=t.getBBox();r.setAttribute('x',b.x-7);r.setAttribute('y',b.y-4);r.setAttribute('width',b.width+14);r.setAttribute('height',b.height+8);});
  const center=box.querySelector('[data-center-kpi]');if(center){const texts=center.querySelectorAll('text');texts.forEach(t=>{const full=t.textContent;t.setAttribute('data-tooltip',full);if(t.getBBox().width>82)t.style.fontSize=Math.max(13.3,parseFloat(getComputedStyle(t).fontSize)*82/t.getBBox().width)+'px';let n=full.length;while(t.getBBox().width>82&&n>1){n--;t.textContent=full.slice(0,n)+'…';}});}
  if(kind==='slice-icons'&&globalThis.lucide)lucide.createIcons({icons:lucide.icons||lucide,root:box,attrs:{width:24,height:24}});
 }
 box.classList.add('fc-round-preview');draw();
 const legendBox=box.parentElement.querySelector('.fc-legend');legendBox.hidden=kind!=='slice-icons';
 if(kind==='slice-icons')legendBox.innerHTML=rows.map(r=>`<span style="display:inline-flex;align-items:center;gap:5px"><i aria-hidden="true" style="width:7px;height:7px;border-radius:50%;background:var(--fc-${r.color})"></i>${escText(r.name)}</span>`).join('');
 return true;
}
