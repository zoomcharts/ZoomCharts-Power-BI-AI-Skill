// Approved additional feature illustrations. Values are synthetic fixtures, not supplied customer data.
function additionalCardSketch(f,variant){
 const name=variant.split('|')[0],horizontal=name==='combo-bar',temporal=['timeline','timeseries'].includes(name),series=['a','b','ref'];
 const label=['A','B','C','D'],dates=['01 Jan','01 Feb','01 Mar','01 Apr'];
 const xs=temporal?[65,65+230*31/90,65+230*59/90,295]:[65,142,218,295];
 const axis=(max=100)=>{let s='';[0,max/2,max].forEach(v=>{const y=165-v/max*120;s+=line(42,y,325,y)+txt(34,y+4,v+(f.preview==='proportional'?'%':''),'text-anchor="end"');});xs.forEach((x,i)=>s+=txt(x,187,temporal?dates[i]:label[i],'text-anchor="middle" data-x-label'));if(temporal)s+=txt(180,204,'2025','text-anchor="middle"');return s;};
 if(f.preview==='others'){
  const pie=name==='pie',r=65,inner=pie?0:34,cx=180,cy=101,values=[20,13,12,55],labels=['Hardware','Services','Software','Others'];let angle=-Math.PI/2,s='<defs><radialGradient id="additional-others-fill" cx="45%" cy="45%" r="60%"><stop offset="0" stop-color="var(--fc-ref)"/><stop offset="1" stop-color="var(--fc-b)"/></radialGradient></defs>';
  values.forEach((v,i)=>{const a=angle,b=a+v/100*Math.PI*2,polar=(radius,t)=>[cx+radius*Math.cos(t),cy+radius*Math.sin(t)],p1=polar(r,a),p2=polar(r,b),p3=polar(inner,b),p4=polar(inner,a),large=v>50?1:0;let d;
   if(i===3){const steps=Math.ceil((b-a)*180/Math.PI/3)*2;let outer='M'+polar(67,a);for(let j=1;j<=steps;j++){outer+=' L'+polar(j%2?71:67,a+(b-a)*j/steps);}d=pie?outer+` L${cx},${cy}Z`:outer+` L${p3} A${inner},${inner} 0 ${large},0 ${p4}Z`;}
   else d=pie?`M${cx},${cy} L${p1} A${r},${r} 0 ${large},1 ${p2}Z`:`M${p1} A${r},${r} 0 ${large},1 ${p2} L${p3} A${inner},${inner} 0 ${large},0 ${p4}Z`;
   s+=`<path data-others-slice="${i}" ${i===3?'data-serrated-others="true"':''} d="${d}" fill="${i===3?'url(#additional-others-fill)':'var(--fc-'+['a','b','ref'][i]+')'}" stroke="var(--fc-bg)" stroke-width="${i===3?.7:1.25}"/>`;
   const mid=(a+b)/2,edge=polar(r+3,mid),end=polar(r+19,mid),left=end[0]<cx;
   s+=line(...edge,...end,'b')+txt(end[0]+(left?-5:5),end[1]+4,labels[i]+' '+v+'%',`text-anchor="${left?'end':'start'}" data-slice-label`);angle=b;
  });
  s+=txt(180,218,'7 smaller categories · 55% combined','text-anchor="middle"');
  s+='<foreignObject x="117" y="61" width="26" height="28"><div xmlns="http://www.w3.org/1999/xhtml" class="fc-click-pointer"><i data-lucide="mouse-pointer-2" aria-hidden="true"></i></div></foreignObject>';
  return s;
 }
 if(f.preview==='proportional'){
  const rows=[[45,35,20],[25,45,30],[60,25,15],[35,25,40]];let s='';
  if(horizontal){[0,50,100].forEach(v=>{const x=53+v*2.7;s+=line(x,30,x,162)+txt(x,183,v+'%','text-anchor="middle"');});rows.forEach((row,i)=>{let sum=0;row.forEach((v,j)=>{s+=`<rect data-proportion="${v}" x="${53+sum*2.7}" y="${40+i*30}" width="${v*2.7}" height="20" fill="var(--fc-${series[j]})"/>`;sum+=v;});s+=txt(40,54+i*30,label[i],'text-anchor="end"');});}
  else{s+=axis();rows.forEach((row,i)=>{let sum=0;row.forEach((v,j)=>{s+=`<rect data-proportion="${v}" x="${xs[i]-19}" y="${165-(sum+v)*1.2}" width="38" height="${v*1.2}" fill="var(--fc-${series[j]})"/>`;sum+=v;});});}
  return s;
 }
 if(f.preview==='band'){
  const vals=[50,72,93,68];let s='';
  if(horizontal){s+=`<rect data-range-band x="${53+60*2.7}" y="30" width="${25*2.7}" height="128" fill="var(--fc-ref)" fill-opacity=".55"/>`;[0,50,100].forEach(v=>{const x=53+v*2.7;s+=line(x,30,x,162)+txt(x,183,v,'text-anchor="middle"');});vals.forEach((v,i)=>s+=rect(53,40+i*30,v*2.7,16,'a')+txt(40,53+i*30,label[i],'text-anchor="end"'));}
  else{s+=`<rect data-range-band x="42" y="${165-85*1.2}" width="283" height="30" fill="var(--fc-ref)" fill-opacity=".55"/>`+axis();if(name==='line'){s+=`<polyline points="${vals.map((v,i)=>xs[i]+','+(165-v*1.2)).join(' ')}" fill="none" stroke="var(--fc-a)" stroke-width="2"/>`;vals.forEach((v,i)=>s+=dot(xs[i],165-v*1.2,4));}else vals.forEach((v,i)=>s+=rect(xs[i]-12,165-v*1.2,24,v*1.2));}
  return s+txt(180,17,'Acceptable range: 60–85','text-anchor="middle"');
 }
 if(f.preview==='selection'){
  const bubble=name==='bubble',lasso=variant.endsWith('|lasso'),pts=[[76,136],[100,99],[132,117],[157,72],[190,127],[216,81],[251,57],[287,104]],selected=lasso?[1,2,3]:[0,1,2];let s='';
  [0,50,100].forEach(v=>{const x=42+v*2.8,y=165-v*1.25;s+=line(42,y,322,y)+txt(34,y+4,v,'text-anchor="end"')+txt(x,186,v,'text-anchor="middle"');});s+=txt(180,205,'X value','text-anchor="middle"')+txt(42,17,'Y value');
  s+=lasso?'<path data-selection-area d="M80,98 Q82,79 105,82 L145,53 Q167,48 173,72 L151,137 Q120,147 100,133Z" fill="var(--fc-ref)" fill-opacity=".45" stroke="var(--fc-a)" stroke-width="1.2" stroke-dasharray="4 3"/>':'<rect data-selection-area x="55" y="79" width="94" height="78" rx="0" fill="var(--fc-ref)" fill-opacity=".45" stroke="var(--fc-a)" stroke-width="1.2" stroke-dasharray="4 3"/>';
  pts.forEach(([x,y],i)=>s+=dot(x,y,bubble?[9,13,10,8,12,7,11,8][i]:5,selected.includes(i)?'a':'b',selected.includes(i)?1:.5));
  s+='<foreignObject x="143" y="143" width="25" height="26"><div xmlns="http://www.w3.org/1999/xhtml" class="fc-click-pointer"><i data-lucide="mouse-pointer-2" aria-hidden="true"></i></div></foreignObject>';
  return s;
 }
 if(f.preview==='auras'){
  const g=data.additional_geography||data.western_europe;let s='<g data-aura-map>';
  g.countries.forEach(c=>s+=`<path data-country="${c.id}" d="${c.d}" fill="var(--fc-land)"/>`);g.countries.forEach(c=>s+=`<path d="${c.d}" fill="none" stroke="var(--fc-bound)" stroke-width=".65"/>`);
  s+='<path data-map-aura="west" d="M151,66 Q171,61 183,79 L175,108 L168,151 Q168,178 148,175 Q126,173 131,152 L139,112 Q130,89 142,76Z" fill="var(--fc-a)" fill-opacity=".15"/><path data-map-aura="east" d="M215,53 Q234,42 246,62 Q266,65 258,85 Q250,105 230,99 Q208,105 207,85 Q196,65 215,53Z" fill="var(--fc-b)" fill-opacity=".30"/>';
  const pts=[[164.58,82.55],[148.26,155.72],[158,112],[226.35,75.04],[241,65],[243,89]];pts.forEach(([x,y],i)=>s+=dot(x,y,4.5,i<3?'a':'b'));
  s+=txt(128,87,'London','text-anchor="end"')+txt(126,160,'Madrid','text-anchor="end"')+txt(260,79,'Berlin');return s+'</g>';
 }
 if(f.preview==='link-width'){
  const nodes=[[74,100],[277,48],[277,105],[277,165]],weights=[80,40,15],widths=[8,4,1.5];let s='';
  weights.forEach((v,i)=>{const [x,y]=nodes[i+1];s+=line(91,100,x-17,y,'a',`stroke-width="${widths[i]}" data-link-weight="${v}"`);const mx=(91+x-17)/2,my=(100+y)/2;s+=`<rect x="${mx-16}" y="${my-12}" width="32" height="21" rx="5" fill="var(--fc-bg)"/>`+txt(mx,my+3,v,'text-anchor="middle"');});nodes.forEach(([x,y],i)=>s+=dot(x,y,17,i===0?'a':'b')+txt(x,y+4,['A','B','C','D'][i],'text-anchor="middle" style="fill:var(--fc-bg)"'));return s;
 }
 if(f.preview==='change'){
  const vals=[40,55,48,65],rise=vals[3]-vals[0],pct=rise/vals[0]*100;let s='<defs><marker id="additional-change-arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><polygon points="0,0 8,4 0,8" fill="var(--fc-a)"/></marker></defs>';
  if(horizontal){[0,40,80].forEach(v=>{const x=53+v*3.1;s+=line(x,44,x,166)+txt(x,185,v,'text-anchor="middle"');});vals.forEach((v,i)=>s+=rect(53,49+i*29,v*3.1,17)+txt(40,62+i*29,label[i],'text-anchor="end"'));const from=53+40*3.1,to=53+65*3.1;s+=line(from,29,from,165,'b','stroke-width=".8" data-change-reference="first"')+line(to,29,to,165,'b','stroke-width=".8" data-change-reference="last"')+line(from,29,to,29,'a','stroke-width="1.8" marker-end="url(#additional-change-arrow)" data-change-arrow');}
  else{s+=axis(80);if(name==='line'){s+=`<polyline points="${vals.map((v,i)=>xs[i]+','+(165-v*1.5)).join(' ')}" fill="none" stroke="var(--fc-a)" stroke-width="2"/>`;vals.forEach((v,i)=>s+=dot(xs[i],165-v*1.5,4));}else vals.forEach((v,i)=>s+=rect(xs[i]-12,165-v*1.5,24,v*1.5));const from=165-vals[0]*1.5,to=165-vals[3]*1.5;s+=line(42,from,340,from,'b','stroke-width=".8" data-change-reference="first"')+line(42,to,340,to,'b','stroke-width=".8" data-change-reference="last"')+line(340,from,340,to,'a','stroke-width="1.8" marker-end="url(#additional-change-arrow)" data-change-arrow');}
  return s+txt(horizontal?180:338,horizontal?13:53,`+${rise} (+${pct}%)`,(horizontal?'text-anchor="middle"':'text-anchor="end"')+' data-change-label')+txt(180,temporal?222:207,'First: 40 → Last: 65','text-anchor="middle"');
 }
 return '';
}

const additionalSelectionModes={};
function renderAdditionalFeature(f,box,el){
 if(!f.preview.startsWith('additional-'))return false;
 const feature={...f,preview:f.preview.slice('additional-'.length)};
 if(feature.preview==='selection'&&!el.querySelector('[data-selection-mode]')){
  const control=document.createElement('label');control.className='fc-additional-mode';
  control.innerHTML='<span>Selection</span><select data-selection-mode aria-label="Selection method"><option value="rectangle">Rectangular selection</option><option value="lasso">Lasso selection</option></select>';
  el.querySelector('.fc-heading').after(control);
  const select=control.querySelector('select');select.value=additionalSelectionModes[f.id]||'rectangle';
  select.addEventListener('change',()=>{additionalSelectionModes[f.id]=select.value;renderAdditionalFeature(f,box,el);});
 }
 const mode=additionalSelectionModes[f.id]||'rectangle',variant=data.visual+(feature.preview==='selection'?'|'+mode:'');
 box.innerHTML=`<svg viewBox="0 -8 360 ${feature.preview==='change'?244:230}" role="img" aria-label="${esc(f.title+'; illustrative '+data.visual+' example')}">${additionalCardSketch(feature,variant)}</svg>`;
 const captions={others:'Click Others to explore its smaller slices',proportional:'Series A · Series B · Series C',band:'Shaded band = acceptable range',selection:mode==='lasso'?'Lasso selection':'Rectangular selection',auras:'West group · East group · individual nodes','link-width':'Link thickness represents relationship value',change:'Change from the first value to the last'};
 const lg=el.querySelector('.fc-legend');lg.hidden=false;lg.textContent=captions[feature.preview];
 if(['proportional','auras'].includes(feature.preview)){const entries=feature.preview==='auras'?['West group','East group']:['Series A','Series B','Series C'];lg.innerHTML=entries.map((name,i)=>`<span style="display:inline-flex;align-items:center;gap:5px"><i style="width:7px;height:7px;border-radius:50%;background:var(--fc-${['a','b','ref'][i]})"></i>${name}</span>`).join('');}
 if(globalThis.lucide)lucide.createIcons({icons:lucide.icons||lucide,root:el,attrs:{width:20,height:20}});
 return true;
}
