// Approved grayscale Combo/Combo Bar illustrations. Other products retain their own renderers.
function comboProduct(){return ['combo','combo-bar'].includes(data.visual);}
function comboLegend(f){
 if(!comboProduct())return null;
 const pv=data.preview_data,labels=pv.series_labels||['Series A','Series B'],category=pv.rows?.[1]?.label||'B';
 const mixed=pv.rows?(data.visual==='combo-bar'?'Bars':'Columns')+' · '+labels[0]+' | Line · '+labels[1]+(pv.secondary_axis==='shared'?' | Shared scale: '+(pv.unit||'values'):' | Secondary axis: '+(pv.secondary_unit||'example units')):'Columns · Series A | Area · Series B | Line · Series C';
 const custom={'mixed':mixed,'drill':'Click a category → subcategories','clustered':labels.join(' · '),'reference-series':'Actual · Category reference','lollipop':'Actual · Reference marker','category-emphasis':'Category '+category+' emphasized'};
 return custom[f.preview]||null;
}
function comboSketch(f,w){
 if(!comboProduct())return null;
 const pv=data.preview_data,contextual=!!pv.rows,rows=pv.rows||[{label:'A',value:60},{label:'B',value:90},{label:'C',value:75}],k=f.preview,h=data.visual==='combo-bar',xs=rows.map((r,i)=>(i+1)*w/(rows.length+1)),ys=rows.map((r,i)=>48+i*90/(rows.length-1)),v=rows.map(r=>r.value),ref=pv.reference_values||[80,70,90,65].slice(0,rows.length),second=pv.secondary_values||(contextual?v.map(n=>n*.65):[39,59,49]),lineValues=contextual?second:[76,58,98],base=155,origin=62,span=w-102;
 const shared=pv.secondary_axis==='shared',maximum=contextual?Math.max(...v,...(['reference-series','lollipop'].includes(k)?ref:[]),...((k==='clustered'||k==='mixed'&&shared)?second:[]),1):100,scale=n=>n/maximum*100,secondaryMax=shared?maximum:Math.max(...second,1)*1.15,lineScale=n=>contextual?n/secondaryMax*100:n,hasArea=!contextual;
 if(!['mixed','drill','category-emphasis','clustered','reference-series','lollipop'].includes(k))return null;
 const fill=(x,y,width,height,color,attrs='')=>`<rect x="${x}" y="${y}" width="${width}" height="${height}" rx="2" fill="${color}" ${attrs}/>`;
 const p=(x,y,r,color,attrs='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${color}" ${attrs}/>`;
 const poly=(pts,color,width=2.5)=>`<polyline points="${pts.map(p=>p.join(',')).join(' ')}" fill="none" stroke="${color}" stroke-width="${width}" stroke-linejoin="round"/>`;
 const a='var(--fc-a)',b='var(--fc-b)',muted='var(--fc-ref)',accent='var(--fc-emphasis)',bg='var(--fc-bg)';
 const xx=n=>origin+scale(n)/100*span;
 let s='';
 if(k==='mixed'&&hasArea){
  const pts=xs.map((x,i)=>h?[xx(second[i]),ys[i]+8]:[x,base-second[i]]);
  const area=h?[[origin,ys[0]+8],...pts,[origin,ys[2]+8]]:[[xs[0],base],...pts,[xs[2],base]];
  s+=`<polygon data-area-series points="${area.map(p=>p.join(',')).join(' ')}" fill="${muted}" fill-opacity=".6"/>`;
 }
 v.forEach((value,i)=>{
  const color=k==='category-emphasis'?(i===1?accent:muted):k==='mixed'?b:a;
  const clustered=k==='clustered',thickness=k==='lollipop'?8:clustered?12:26;
  if(h){
   const y=ys[i];
   s+=txt(23,y+12,rows[i].label.length>10?rows[i].label.slice(0,9)+'…':rows[i].label);
   s+=fill(origin,y+(k==='lollipop'?5:0),xx(value)-origin,thickness,color,`data-actual="${value}"`);
   if(clustered)s+=fill(origin,y+15,xx(second[i])-origin,12,b,'data-legend-series="B"');
   if(k==='reference-series')s+=line(xx(ref[i]),y-4,xx(ref[i]),y+30,'low','stroke-width="2.5" data-reference-segment');
   if(k==='lollipop')s+=p(xx(ref[i]),y+9,5,bg,`stroke="${a}" stroke-width="2.5" data-reference-marker`);
  }else{
   const x=xs[i],left=clustered?x-15:x-thickness/2;
   s+=fill(left,base-scale(value),thickness,scale(value),color,`data-actual="${value}"`);
   if(clustered)s+=fill(x+3,base-scale(second[i]),12,scale(second[i]),b,'data-legend-series="B"');
   if(k==='reference-series')s+=line(x-17,base-scale(ref[i]),x+17,base-scale(ref[i]),'low','stroke-width="2.5" data-reference-segment');
   if(k==='lollipop')s+=p(x,base-scale(ref[i]),5,bg,`stroke="${a}" stroke-width="2.5" data-reference-marker`);
   s+=txt(x,177,rows[i].label.length>10?rows[i].label.slice(0,9)+'…':rows[i].label,'text-anchor="middle"');
  }
 });
 if(k==='mixed'){
  const pts=xs.map((x,i)=>h?[origin+lineScale(lineValues[i])/100*span,ys[i]+8]:[x,base-lineScale(lineValues[i])]);
  s+=poly(pts,a)+pts.map(([x,y])=>p(x,y,3.5,a)).join('');
 }
 if(k==='drill'){
  const x=contextual?(h?Math.round(origin+(xx(v[1])-origin)*.67):xs[1]+5):h?218:185,y=h?ys[1]+5:base-scale(v[1])+15;
  s+=`<g data-click-cue aria-label="Cursor clicking category ${esc(rows[1].label)}">`;
  s+=line(x-11,y-3,x-16,y-6,'low','stroke-width="1.7"')+line(x-5,y-10,x-7,y-16,'low','stroke-width="1.7"')+line(x+4,y-11,x+7,y-16,'low','stroke-width="1.7"');
  s+=`<foreignObject x="${x-4}" y="${y-4}" width="30" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="fc-click-pointer"><i data-lucide="mouse-pointer-2" aria-hidden="true"></i></div></foreignObject></g>`;
 }
 return `<g data-combo-treatment="${k}">${s}</g>`;
}
