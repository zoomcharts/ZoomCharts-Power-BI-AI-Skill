// Illustrative treatments only. Inlined into the standalone gallery by the renderer.
function extendedSketch(f,w){
 const k=f.preview,colors=['a','b','low'],base=145;
 if(data.visual==='line'&&k==='drill')return lineClickSketch(w);
 const marker=(x,y,n,c='a')=>dot(x,y,13,c)+txt(x,y+4,n,'text-anchor="middle" style="fill:var(--fc-bg)"');
 const frame=s=>`<g data-treatment="${esc(k)}">${s}</g>`;
 if(data.visual==='line'&&['drill','filter','stack'].includes(k)){
  const pts=[[w*.13,126],[w*.37,75],[w*.62,102],[w*.86,53]],poly=ps=>ps.map(p=>p.join(',')).join(' ');let s='';
  if(k==='stack')s+=`<polygon points="${w*.13},145 ${poly(pts)} ${w*.86},145" fill="var(--fc-a)" opacity=".55"/><polygon points="${w*.13},145 ${poly(pts.map(([x,y])=>[x,y+20]))} ${w*.86},145" fill="var(--fc-b)"/>`;
  else{s+=`<polyline points="${poly(pts)}" fill="none" stroke="var(--fc-a)" stroke-width="2"/>`;if(k==='filter')s+=dot(pts[1][0],pts[1][1],7,'b');}
  return frame(s+txt(12,20,k==='drill'?'North → Cities':k==='stack'?'Additive stacked areas · example':'Selected point → related context'));
 }
 if(k.startsWith('points-')&&k!=='points-size'){
  const pts=[[.16,128],[.32,108],[.48,117],[.65,70],[.81,43]];let s=line(30,150,w-20,150)+line(30,30,30,150);
  if(k==='points-regions')s+=rect(w*.5,30,w*.5-20,60,'b',.15);
  if(k==='points-thresholds'||k==='points-regions')s+=line(30,90,w-20,90,'b','stroke-dasharray="5 4"')+line(w*.5,30,w*.5,150,'b','stroke-dasharray="5 4"');
  if(k==='points-regression'){const mx=pts.reduce((a,p)=>a+p[0],0)/pts.length,my=pts.reduce((a,p)=>a+p[1],0)/pts.length,slope=pts.reduce((a,p)=>a+(p[0]-mx)*(p[1]-my),0)/pts.reduce((a,p)=>a+(p[0]-mx)**2,0),at=x=>my+slope*(x-mx);s+=line(w*.12,at(.12),w*.87,at(.87),'b','stroke-width="2"');}
  pts.forEach(([x,y],i)=>{if(k==='points-images')s+=dot(x*w,y,15,'ref')+featureIcon(x*w,y,['user','building-2','package','user','building-2'][i],22);else s+=dot(x*w,y,7,k==='points-categories'?colors[i%3]:'a');});
  return frame(s+txt(12,20,k==='points-regression'?'Association trend · example':'Measure Y')+txt(w-12,170,'Measure X','text-anchor="end"'));
 }
 if(k==='graph-auras'||k==='graph-multiple-links'){
  const x1=w*.27,x2=w*.73;let s='';
  if(k==='graph-auras'){
   s+=dot(x1,90,54,'a',.15)+dot(x2,90,54,'b',.15);
   [[x1,65],[x1-20,110],[x1+20,110],[x2,65],[x2-20,110],[x2+20,110]].forEach(([x,y],i)=>{s+=line(x,y,i<3?x2:x1,90)+dot(x,y,9,i<3?'a':'b');});
   s+=txt(x1,165,'Group A','text-anchor="middle"')+txt(x2,165,'Group B','text-anchor="middle"');
  }else{
   const arrow=(x,y,c)=>`<path d="M${x-8},${y-5} L${x},${y} L${x-8},${y+5}" fill="none" stroke="var(--fc-${c})"/>`;
   s+=`<path d="M${x1},90 Q${w*.5},20 ${x2},90" fill="none" stroke="var(--fc-a)"/><path d="M${x2},90 Q${w*.5},155 ${x1},90" fill="none" stroke="var(--fc-b)"/>`;
   s+=arrow(w*.57,58,'a')+`<path d="M${w*.43+8},121 L${w*.43},116 L${w*.43+8},111" fill="none" stroke="var(--fc-b)"/>`;
   s+=marker(x1,90,'A')+marker(x2,90,'B','b')+txt(w*.5,35,'supplies →','text-anchor="middle"')+txt(w*.5,157,'← pays','text-anchor="middle"');
  }return frame(s);
 }
 if(k==='map-custom-shapes'||k==='map-shape-conditional'){
  let s=mapSketch({...f,preview:'map-shapes'},true,w),sx=w/320;
  data.map.overview.paths.forEach((p,i)=>{s+=`<path d="${p.d}" transform="scale(${sx},.9375)" fill="var(--fc-${k==='map-shape-conditional'?colors[i%3]:'ref'})" fill-opacity=".35" stroke="var(--fc-a)" stroke-width="${k==='map-custom-shapes'?2:1}"/>`;});
  return frame(s+txt(10,18,k==='map-custom-shapes'?'Example GeoJSON layer · sourced geometry':'Region performance colors · example'));
 }
 if(k==='waterfall'||k.startsWith('waterfall-')){
  const subtotal=k==='waterfall-subtotals',levels=subtotal?[80,110,110,95,120,120]:[80,110,95,120,120],start=subtotal?[0,80,0,110,95,0]:[0,80,110,95,0],labels=subtotal?['Open','+30','Subtotal','−15','+25','Close']:['Open','+30','−15','+25','Close'],step=(w-60)/levels.length;let s='';
  levels.forEach((v,i)=>{const x=35+i*step,total=i===0||i===levels.length-1||subtotal&&i===2,y=base-Math.max(v,start[i])*.8,h=(total?v:Math.abs(v-start[i]))*.8,c=total&&i>0?'b':v<start[i]?'low':'a';
   if(k==='waterfall-clustered'&&i>0&&i<4){s+=rect(x-13,y,11,h*.65,c)+rect(x+1,y+h*.65,11,h*.35,'b');}
   else{s+=rect(x-12,y,24,h,c);if(k==='waterfall-stacked'&&i>0&&i<4)s+=rect(x-12,y,24,h*.4,'b');}
   s+=txt(x,165,labels[i],'text-anchor="middle"');
   if(i<levels.length-1)s+=line(x+12,base-v*.8,x+step-12,base-v*.8);
  });
  if(k==='waterfall-sequence')levels.forEach((v,i)=>s+=txt(35+i*step,base-Math.max(v,start[i])*.8-10,String(i+1),'text-anchor="middle"'));
  if(k==='waterfall-subtotals')s+=txt(35+2*step,base-110*.8-10,'110','text-anchor="middle"');
  if(k==='waterfall-threshold')s+=line(20,base-100*.8,w-15,base-100*.8,'b','stroke-dasharray="5 4"')+txt(w-12,base-100*.8-7,'Reference 100','text-anchor="end"');
  if(k==='waterfall-change')s+=line(20,36,w-30,36,'b')+txt(w*.5,26,'80 → 120 · change +40','text-anchor="middle"');
  if(k==='waterfall-comments')s+=rect(w*.43,8,145,27,'ref')+txt(w*.43+7,27,'Price adjustment')+line(w*.5,35,35+2*step,base-95*.8);
  return frame(s);
 }
 if(data.visual==='line'&&['conditional','threshold'].includes(k)){
  const rows=data.preview_data.rows||[{label:'A',value:55},{label:'B',value:95},{label:'C',value:70},{label:'D',value:105}],vals=rows.map(r=>r.value),refs=data.preview_data.reference_values||vals.map(()=>80),max=Math.max(...vals,...refs,1),pts=vals.map((v,i)=>[(i+1)*w/(vals.length+1),base-v/max*105]),rp=refs.map((v,i)=>[(i+1)*w/(vals.length+1),base-v/max*105]);let s=`<polyline points="${rp.map(p=>p.join(',')).join(' ')}" fill="none" stroke="var(--fc-b)" stroke-dasharray="5 4"/>`+txt(w-12,25,'Reference · '+(data.preview_data.unit||'example units'),'text-anchor="end"');
  pts.forEach(([x,y],i)=>{const below=vals[i]<refs[i],color=k==='conditional'&&below?'low':'a';s+=`<g data-condition-label="${esc(rows[i].label)}" data-actual="${vals[i]}" data-reference="${refs[i]}" data-rule-result="${below?'below':'met'}">`;if(i)s+=line(pts[i-1][0],pts[i-1][1],x,y,color,'stroke-width="3"');s+=dot(x,y,4,color)+txt(x,165,rows[i].label,'text-anchor="middle"')+'</g>';});return frame(s);
 }
 if(['multi-series','clustered','reference-series','lollipop','category-emphasis','line-patterns'].includes(k)){
  const rows=data.preview_data.rows||[{label:['timeline','timeseries'].includes(data.visual)?'Jan':'A',value:60},{label:['timeline','timeseries'].includes(data.visual)?'Feb':'B',value:90},{label:['timeline','timeseries'].includes(data.visual)?'Mar':'C',value:75}],vals=rows.map(r=>r.value),refs=data.preview_data.reference_values||vals.map((v,i)=>[80,70,90,65][i]),other=data.preview_data.secondary_values||vals.map(v=>v*.65),max=Math.max(...vals,...refs,...other,1),horizontal=data.visual==='combo-bar',isLine=data.visual==='line',scale=v=>v/max*100;let s='';const points=[],p2=[];
  rows.forEach((r,i)=>{const x=(i+1)*w/(rows.length+1),y=35+i*32,c=k==='category-emphasis'?(i===1?'b':'ref'):'a',n=scale(r.value),n2=scale(other[i]),ref=scale(refs[i]);
   if(horizontal){const origin=65,span=w-100,xx=v=>origin+v/100*span;
    s+=txt(12,y+11,r.label.length>8?r.label.slice(0,7)+'…':r.label);
    if(k==='lollipop')s+=line(origin,y+7,xx(n),y+7,'a','stroke-width="3"')+dot(xx(n),y+7,6)+line(xx(ref),y-6,xx(ref),y+19,'b','stroke-width="2"');
    else{s+=rect(origin,y,xx(n)-origin,k==='clustered'||k==='multi-series'?10:16,c);if(k==='clustered'||k==='multi-series')s+=rect(origin,y+12,xx(n2)-origin,10,'b');if(k==='reference-series')s+=line(xx(ref),y-4,xx(ref),y+20,'b','stroke-width="3"');}
   }else{
    points.push([x,base-n]);p2.push([x,base-n2]);
    if(k==='lollipop')s+=line(x,base,x,base-n,'a','stroke-width="3"')+dot(x,base-n,6)+line(x-13,base-ref,x+13,base-ref,'b','stroke-width="2"');
    else if(!isLine){s+=rect(x-13,base-n,k==='clustered'||k==='multi-series'?12:26,n,c);if(k==='clustered'||k==='multi-series')s+=rect(x+2,base-n2,12,n2,'b');if(k==='reference-series')p2[i]=[x,base-ref];}
    s+=txt(x,167,r.label.length>10?r.label.slice(0,9)+'…':r.label,'text-anchor="middle"');
   }
  });
  const poly=(ps,c,extra='')=>`<polyline points="${ps.map(p=>p.join(',')).join(' ')}" fill="none" stroke="var(--fc-${c})" stroke-width="2" ${extra}/>`;
  if(!horizontal&&(isLine||k==='reference-series')){if(isLine)s+=poly(points,'a');s+=poly(p2,'b',k==='line-patterns'?'stroke-dasharray="6 4"':'');if(k==='line-patterns')s+=poly(points.map(([x,y])=>[x,y+22]),'low','stroke-dasharray="1 4"');}
  return frame(s+txt(12,18,'Comparable series · illustrative'));
 }
 return null;
}

// Approved Line point-click illustration; supplied rows retain their values.
function lineClickSketch(w){
 const pv=data.preview_data,rows=pv.rows,labels=rows?rows.map(r=>r.label):['A','B','C','D'],maximum=rows?Math.max(...rows.map(r=>r.value),1):1;
 const pts=rows?rows.map((r,i)=>[(i+1)*w/(rows.length+1),145-r.value/maximum*100]):[[w*.13,126],[w*.37,75],[w*.62,102],[w*.86,53]];
 let s=`<polyline points="${pts.map(p=>p.join(',')).join(' ')}" fill="none" stroke="var(--fc-a)" stroke-width="2.5"/>`;
 pts.forEach(([x,y],i)=>{s+=dot(x,y,4.5,'a')+txt(x,167,labels[i].length>12?labels[i].slice(0,11)+'…':labels[i],'text-anchor="middle"');});
 const [x,y]=pts[1];
 s+=`<g data-point-click aria-label="Cursor clicking point ${esc(labels[1])}">`+line(x-9,y-4,x-14,y-7,'low','stroke-width="1.7"')+line(x-3,y-10,x-5,y-16,'low','stroke-width="1.7"')+line(x+6,y-9,x+9,y-14,'low','stroke-width="1.7"');
 s+=`<foreignObject x="${y>115?x-29:x+1}" y="${y>115?y-33:y+1}" width="30" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="fc-click-pointer" ${y>115?'style="transform:rotate(180deg);width:30px;height:34px"':''}><i data-lucide="mouse-pointer-2" aria-hidden="true"></i></div></foreignObject></g>`;
 return s;
}
