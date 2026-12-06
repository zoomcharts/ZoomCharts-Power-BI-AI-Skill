// Approved Scatter and Bubble feature illustrations; synthetic coordinates only.
function scatterReviewSketch(f,w){
 const k=f.preview;if(!['points-thresholds','scatter-drill','scatter-group-style'].includes(k))return null;
 const pts=[[.16,128],[.32,108],[.48,117],[.65,70],[.81,43]];
 let s=line(30,150,w-20,150)+line(30,30,30,150);
 if(k==='points-thresholds'){
  s+=line(30,90,w-20,90,'a','stroke-width="2.3" stroke-dasharray="6 4" data-threshold="y"')+line(w*.5,30,w*.5,150,'a','stroke-width="2.3" stroke-dasharray="6 4" data-threshold="x"');
  s+=txt(w-22,82,'Y threshold','text-anchor="end"')+txt(w*.5+7,39,'X threshold');
 }
 pts.forEach(([xx,y],i)=>{const x=xx*w;
  if(k!=='scatter-group-style')s+=dot(x,y,7,'a');
  else if(i%3===0)s+=`<circle data-group="A" cx="${x}" cy="${y}" r="7" fill="var(--fc-a)"/>`;
  else if(i%3===1)s+=`<rect data-group="B" x="${x-7}" y="${y-7}" width="14" height="14" rx="1" fill="var(--fc-b)"/>`;
  else s+=`<polygon data-group="C" points="${x},${y-9} ${x+9},${y+7} ${x-9},${y+7}" fill="var(--fc-ref)" stroke="var(--fc-b)" stroke-width="1"/>`;
 });
 if(k==='scatter-drill'){
  const x=pts[3][0]*w,y=pts[3][1];
  s+='<g data-scatter-click aria-label="Cursor clicking a scatter point">'+line(x-9,y-4,x-14,y-7,'low','stroke-width="1.7"')+line(x-3,y-10,x-5,y-16,'low','stroke-width="1.7"')+line(x+6,y-9,x+9,y-14,'low','stroke-width="1.7"');
  s+=`<foreignObject x="${x+1}" y="${y+1}" width="30" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="fc-click-pointer"><i data-lucide="mouse-pointer-2" aria-hidden="true"></i></div></foreignObject></g>`;
 }
 return s+txt(12,20,'Measure Y')+txt(w-12,170,'Measure X','text-anchor="end"');
}


function bubbleReviewSketch(f,w){
 const k=f.preview;if(!['points-thresholds','bubble-drill','bubble-group-style','points-size'].includes(k))return null;
 const pts=[[.16,128],[.32,108],[.48,117],[.65,70],[.81,43]];
 let s=line(30,150,w-20,150)+line(30,30,30,150);
 if(k==='points-thresholds'){
  s+=line(30,90,w-20,90,'a','stroke-width="2.3" stroke-dasharray="6 4" data-threshold="y"')+line(w*.5,30,w*.5,150,'a','stroke-width="2.3" stroke-dasharray="6 4" data-threshold="x"');
  s+=txt(w-22,82,'Y threshold','text-anchor="end"')+txt(w*.5+7,39,'X threshold');
 }
 pts.forEach(([xx,y],i)=>{const x=xx*w,size=[7,10,14,11,17][i],half=size*Math.sqrt(Math.PI)/2,tri=size*Math.sqrt(4*Math.PI/(3*Math.sqrt(3)));
  if(k!=='bubble-group-style')s+=dot(x,y,size,'a');
  else if(i%3===0)s+=`<circle data-group="A" cx="${x}" cy="${y}" r="${size}" fill="var(--fc-a)"/>`;
  else if(i%3===1)s+=`<rect data-group="B" x="${x-half}" y="${y-half}" width="${half*2}" height="${half*2}" rx="1" fill="var(--fc-b)"/>`;
  else s+=`<polygon data-group="C" points="${x},${y-tri} ${x+tri*Math.sqrt(3)/2},${y+tri/2} ${x-tri*Math.sqrt(3)/2},${y+tri/2}" fill="var(--fc-ref)" stroke="var(--fc-b)" stroke-width="1"/>`;
 });
 if(k==='bubble-drill'){
  const x=pts[3][0]*w,y=pts[3][1];
  s+='<g data-bubble-click aria-label="Cursor clicking a bubble">'+line(x-9,y-4,x-14,y-7,'low','stroke-width="1.7"')+line(x-3,y-10,x-5,y-16,'low','stroke-width="1.7"')+line(x+6,y-9,x+9,y-14,'low','stroke-width="1.7"');
  s+=`<foreignObject x="${x+1}" y="${y+1}" width="30" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="fc-click-pointer"><i data-lucide="mouse-pointer-2" aria-hidden="true"></i></div></foreignObject></g>`;
 }
 return s+txt(12,20,'Measure Y')+txt(w-12,170,'Measure X','text-anchor="end"');
}


function pointCardSketch(f,w){
 if(data.visual==='scatter')return scatterReviewSketch(f,w);
 if(data.visual!=='bubble')return null;
 const reviewed=bubbleReviewSketch(f,w);if(reviewed!==null)return reviewed;
 const k=f.preview;if(!['points-regions','points-regression','points-images'].includes(k))return null;
 const pts=[[.16,128],[.32,108],[.48,117],[.65,70],[.81,43]];
 let s=line(30,150,w-20,150)+line(30,30,30,150);
 if(k==='points-regions')s+=rect(w*.5,30,w*.5-20,60,'b',.15)+line(30,90,w-20,90,'b','stroke-dasharray="5 4"')+line(w*.5,30,w*.5,150,'b','stroke-dasharray="5 4"');
 if(k==='points-regression'){const mx=pts.reduce((a,p)=>a+p[0],0)/pts.length,my=pts.reduce((a,p)=>a+p[1],0)/pts.length,slope=pts.reduce((a,p)=>a+(p[0]-mx)*(p[1]-my),0)/pts.reduce((a,p)=>a+(p[0]-mx)**2,0),at=x=>my+slope*(x-mx);s+=line(w*.12,at(.12),w*.87,at(.87),'b','stroke-width="2"');}
 pts.forEach(([x,y],i)=>{if(k==='points-images')s+=dot(x*w,y,[13,15,18,14,20][i],'ref')+featureIcon(x*w,y,['user','building-2','package','user','building-2'][i],[18,21,25,20,27][i]);else s+=dot(x*w,y,[7,10,14,11,17][i],'a');});
 return `<g data-treatment="${esc(k)}">`+s+txt(12,20,k==='points-regression'?'Association trend · example':'Measure Y')+txt(w-12,170,'Measure X','text-anchor="end"')+'</g>';
}
function pointCardLegend(f,lg){
 if(!['scatter','bubble'].includes(data.visual))return;
 if(['scatter-group-style','bubble-group-style'].includes(f.preview)){
  lg.hidden=false;lg.innerHTML='<span><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="6" fill="var(--fc-a)"/></svg> Group A</span><span><svg viewBox="0 0 16 16" aria-hidden="true"><rect x="2" y="2" width="12" height="12" rx="1" fill="var(--fc-b)"/></svg> Group B</span><span><svg viewBox="0 0 16 16" aria-hidden="true"><polygon points="8,1 15,14 1,14" fill="var(--fc-ref)" stroke="var(--fc-b)"/></svg> Group C</span>';
 }
 if(data.visual==='bubble'){if(lg.hidden)lg.textContent='';lg.hidden=false;lg.insertAdjacentHTML('beforeend','<span>Bubble area · additional measure</span>');}
}
