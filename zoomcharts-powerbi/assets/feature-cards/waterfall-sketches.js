// Approved Waterfall examples. Values, category names and comments are illustrative fixtures.
function waterfallCardSketch(f,w){
 if(data.visual!=='waterfall')return null;
 const k=f.preview;if(k!=='waterfall'&&!k.startsWith('waterfall-'))return null;
 const base=158,scale=.82,bar=24,up='a',down='ref';
 const block=(x,start,end,c,width=bar,attrs='')=>`<rect ${attrs} x="${x-width/2}" y="${base-Math.max(start,end)*scale}" width="${width}" height="${Math.abs(end-start)*scale}" rx="2" fill="var(--fc-${c})"/>`;
 const number=(x,y,n,attrs='')=>txt(x,y,n,`text-anchor="middle" ${attrs}`);
 const delta=v=>(v>0?'+':v<0?'−':'')+Math.abs(v);
 let s=line(18,base,w-18,base,'border');
 if(k==='waterfall-stacked'){
  const categories=['Hardware','Services','Software'],values=[[27,18],[18,12],[-9,-6]],xs=[68,180,292];let running=0;
  values.forEach((parts,i)=>{const start=running;parts.forEach((v,j)=>{s+=block(xs[i],running,running+v,j?'b':'a',30,`data-stack-component="${j}"`);running+=v;});
   s+=number(xs[i],base-Math.max(start,running)*scale-9,delta(parts.reduce((a,b)=>a+b,0)))+number(xs[i],181,categories[i]);
   if(i<2)s+=line(xs[i]+15,base-running*scale,xs[i+1]-15,base-running*scale,'bound');
  });return `<g data-waterfall-stacked>${s}</g>`;
 }
 if(k==='waterfall-clustered'){
  const first=120,values=[-10,-20,-30],labels=['Asia Pacific','Europe','N. America'],xs=[112,180,248],end=first+values.reduce((a,b)=>a+b,0);let running=first;
  s+=block(40,0,first,'a',44,'data-main-category="Enterprise"')+number(40,base-first*scale-8,first)+number(40,181,'Enterprise');
  s+=line(62,base-first*scale,98,base-first*scale,'bound');
  values.forEach((v,i)=>{const start=running;running+=v;s+=block(xs[i],start,running,'b',28,`data-middle-breakdown="${labels[i]}"`)+number(xs[i],base-Math.max(start,running)*scale-8,delta(v))+number(xs[i],181,labels[i]);
   s+=line(xs[i]+14,base-running*scale,i<2?xs[i+1]-14:298,base-running*scale,'bound');
  });
  s+=block(320,0,end,'a',44,'data-main-category="SMB"')+number(320,base-end*scale-8,end)+number(320,181,'SMB');
  return `<g data-waterfall-clustered>${s}</g>`;
 }
 const subtotal=k==='waterfall-subtotals',comments=k==='waterfall-comments',change=k==='waterfall-change';
 const labels=subtotal?['Prior','Volume','Subtotal','Mix','Price','Current']:['Prior','Volume','Mix','Price','Current'];
 const starts=subtotal?[0,80,0,110,95,0]:[0,80,110,95,0],ends=subtotal?[80,110,110,95,120,120]:[80,110,95,120,120];
 const xs=labels.map((_,i)=>comments?32+i*44:38+i*(w-76)/(labels.length-1));
 labels.forEach((label,i)=>{const total=i===0||i===labels.length-1||subtotal&&i===2,c=total?'a':ends[i]<starts[i]?down:'b',width=comments?18:bar;
  s+=block(xs[i],starts[i],ends[i],c,width,`data-waterfall-category="${label}"`);
  s+=number(xs[i],181,label);
  if(change&&total)s+=number(xs[i],base-ends[i]*scale+17,ends[i],'style="fill:var(--fc-bg);font-weight:600"');
  else if(k==='waterfall-threshold'&&total&&Math.abs((base-ends[i]*scale-8)-(base-100*scale))<16)s+=number(xs[i],base-ends[i]*scale+17,ends[i],'style="fill:var(--fc-bg);font-weight:600"');
  else if(!change&&!comments)s+=number(xs[i],base-Math.max(starts[i],ends[i])*scale-8,total?ends[i]:delta(ends[i]-starts[i]));
  if(i<labels.length-1)s+=line(xs[i]+width/2,base-ends[i]*scale,xs[i+1]-width/2,base-ends[i]*scale,'bound');
 });
 if(k==='waterfall-sequence')xs.forEach((x,i)=>{s+=dot(x,19,9,'land')+number(x,23,i+1,'style="font-weight:600"');});
 if(k==='waterfall-threshold')s+=line(18,base-100*scale,w-18,base-100*scale,'a','stroke-width="1.7" stroke-dasharray="5 4"')+txt(w-18,28,'Reference: 100','text-anchor="end"');
 if(change){const first=ends[0],last=ends.at(-1),pct=(last-first)/Math.abs(first)*100;
  s+='<defs><marker id="waterfall-change-arrowhead" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto"><polygon points="0,0 8,4 0,8" fill="var(--fc-a)"/></marker></defs>';
  s+=`<polyline data-change-arrow points="${xs[0]},${base-first*scale-5} ${xs[0]},28 ${xs.at(-1)},28 ${xs.at(-1)},${base-last*scale-5}" fill="none" stroke="var(--fc-a)" stroke-width="1.8" marker-end="url(#waterfall-change-arrowhead)"/>`+number(w/2,18,(pct>0?'+':'')+pct+'%','data-change-percent style="font-weight:700"');
 }
 if(comments){const x=xs[3],y=base-ends[3]*scale-13;
  s+=`<g data-comment-marker>`+dot(x,y,9,'a')+number(x,y+4,'1','style="fill:var(--fc-bg);font-weight:600"')+'</g>';
  s+=line(238,53,238,143,'border')+'<g data-side-comment>'+dot(254,82,9,'a')+number(254,86,'1','style="fill:var(--fc-bg);font-weight:600"')+txt(270,78,'Price')+txt(270,96,'adjustment')+'</g>';
 }
 return s;
}

function waterfallCardLegend(f,lg){
 if(data.visual!=='waterfall')return;
 const entries=f.preview==='waterfall-clustered'?['Main category','Breakdown movement']:f.preview==='waterfall-stacked'?['Component A','Component B']:null;
 if(!entries)return;
 lg.hidden=false;lg.innerHTML=entries.map((name,i)=>'<span style="display:inline-flex;align-items:center;gap:5px"><i aria-hidden="true" style="width:7px;height:7px;border-radius:50%;background:var(--fc-'+(i?'b':'a')+')"></i>'+name+'</span>').join('');
}
