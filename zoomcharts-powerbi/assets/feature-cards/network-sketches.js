// Approved Network illustrations; categorical inputs, not Graph source/target relationships.
function networkCardSketch(f,w){
 if(data.visual!=='network')return null;
 const k=f.preview,nodes=[[180,35,0],[106,94,1],[254,94,1],[68,157,2],[164,157,2],[276,157,2]],edges=[[0,1],[0,2],[1,3],[1,4],[2,5]],names=['Firm','Sales','Support','Alex','Sam','Lee'],colors=['a','b','ref'];
 const disk=(x,y,r,c,extra='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="var(--fc-${c})" ${extra}/>`;
 if(k==='network-layout-radial'){
  const pts=[[105,100],[165,88],[226,119],[50,128],[46,91],[65,53],[107,32],[151,35],[187,30],[238,67],[284,75],[308,114],[288,153],[246,178],[204,165]],links=[[0,1],[1,2],[0,3],[0,4],[0,5],[0,6],[1,7],[1,8],[2,9],[2,10],[2,11],[2,12],[2,13],[2,14]];let s='';
  links.forEach(([a,b])=>s+=line(...pts[a],...pts[b]));pts.forEach(([x,y],i)=>{s+=disk(x,y,i<3?16:11,i<3?'a':'b')+txt(x,y+4,i<3?[12,8,6][i]:1,'text-anchor="middle" style="fill:var(--fc-bg);font-size:11.5px"');});return `<g data-network-radial>${s}</g>`;
 }
 if(k==='network-layout-big-data'){
  const hubs=[[83,58],[273,55],[92,146],[267,147]],pts=[[180,98,0]];let s='';
  hubs.forEach(([x,y],i)=>{s+=line(180,98,x,y);pts.push([x,y,1]);for(let j=0;j<5;j++){const a=j*Math.PI*2/5,xx=x+32*Math.cos(a),yy=y+27*Math.sin(a);s+=line(x,y,xx,yy);pts.push([xx,yy,2]);}});
  pts.forEach(([x,y,group])=>s+=disk(x,y,group===0?13:group===1?9:5,colors[group]));return `<g data-network-big-data>${s}</g>`;
 }
 let pts=nodes.map(p=>p.slice());
 if(k==='network-layout-dynamic')pts=[[175,92,0],[91,49,1],[268,61,1],[59,142,2],[141,164,2],[288,147,2]];
 if(k==='network-layout-static')pts=[[95,48,0],[180,48,1],[265,48,1],[95,142,2],[180,142,2],[265,142,2]];
 const textNodes=k==='network-text',sizing=k==='network-size',linkLabels=k==='network-link-labels',values=[100,60,40,35,25,40];
 let s='';
 edges.forEach(([a,b],i)=>{const [x1,y1]=pts[a],[x2,y2]=pts[b],dx=x2-x1,dy=y2-y1,length=Math.hypot(dx,dy),inset=textNodes?18:0,aa=[x1+dx/length*inset,y1+dy/length*inset],bb=[x2-dx/length*inset,y2-dy/length*inset];
  s+=line(...aa,...bb);
  if(linkLabels){const x=(x1+x2)/2,y=(y1+y2)/2;s+=`<rect x="${x-13}" y="${y-10}" width="26" height="18" rx="5" fill="var(--fc-soft)" data-link-label-background/>`+txt(x,y+4,[60,40,35,25,40][i],'text-anchor="middle" data-link-label');}
 });
 pts.forEach(([x,y,group],i)=>{
  if(textNodes){s+=`<g data-network-text><rect x="${x-42}" y="${y-17}" width="84" height="34" rx="17" fill="var(--fc-soft)"/>`+txt(x,y+4,names[i],'text-anchor="middle"')+'</g>';return;}
  const radius=sizing?Math.sqrt(values[i])*2.1:11,color=k==='network-colors'||sizing?colors[group]:'a';
  if(k==='network-images')s+=`<image data-network-image="${group}" href="${data.network_images[group]}" x="${x-14}" y="${y-14}" width="28" height="28"/>`;
  else if(k==='network-shapes'&&group===1)s+=`<rect data-network-shape="rectangle" x="${x-11}" y="${y-11}" width="22" height="22" rx="1" fill="var(--fc-b)"/>`;
  else if(k==='network-shapes'&&group===2)s+=`<path data-network-shape="droplet" d="M${x},${y+15} C${x-4},${y+9} ${x-11},${y+4} ${x-11},${y-2} A11,11 0 1,1 ${x+11},${y-2} C${x+11},${y+4} ${x+4},${y+9} ${x},${y+15}Z" fill="var(--fc-ref)" stroke="var(--fc-b)" stroke-width=".7"/>`;
  else s+=disk(x,y,radius,color,k==='network-shapes'?'data-network-shape="circle"':'');
  if(sizing)s+=txt(x,y+4,values[i],`text-anchor="middle" style="fill:var(--fc-${group===0?'bg':'fg'});font-size:11.5px"`);
  const labelRadius=k==='network-images'?14:radius;
  if(!['network-layout-dynamic','network-layout-hierarchy','network-layout-static'].includes(k)){
   if(group===0)s+=txt(x,y-labelRadius-8,names[i],'text-anchor="middle"');
   else if(group===1)s+=txt(x+(i===1?-1:1)*(labelRadius+8),y+4,names[i],i===1?'text-anchor="end"':'text-anchor="start"');
   else s+=txt(x,y+labelRadius+19+(k==='network-shapes'?4:0),names[i],'text-anchor="middle"');
  }
 });
 if(k==='network-layout-static')s+=featureIcon(310,23,'pin',19);
 return `<g data-network-treatment="${k}">${s}</g>`;
}
function networkCardLegend(f,lg){
 if(data.visual!=='network')return;
 const captions={'network-layout-dynamic':'Dynamic layout','network-layout-big-data':'Big Data Dynamic layout','network-layout-hierarchy':'Hierarchy layout','network-layout-radial':'Radial category branches','network-layout-static':'Static layout · manual positions','network-link-labels':'Numeric or textual link labels','network-size':'Node size encodes the numeric measure','network-text':'Compact text-only nodes'};
 if(['network-colors','network-shapes','network-images'].includes(f.preview)){
  const symbols=['<circle cx="8" cy="8" r="6" fill="var(--fc-a)"/>','<rect x="2" y="2" width="12" height="12" rx="1" fill="var(--fc-b)"/>','<path d="M8,15 C5,11 2,8 2,6 A6,6 0 1,1 14,6 C14,8 11,11 8,15Z" fill="var(--fc-ref)" stroke="var(--fc-b)" stroke-width=".6"/>'];
  lg.hidden=false;lg.innerHTML=['Organization','Teams','People'].map((name,i)=>{const symbol=f.preview==='network-images'?`<img src="${data.network_images[i]}" width="15" height="15" alt="" style="filter:grayscale(1);object-fit:contain"/>`:f.preview==='network-shapes'?`<svg width="15" height="15" viewBox="0 0 16 16" aria-hidden="true">${symbols[i]}</svg>`:`<i aria-hidden="true" style="width:7px;height:7px;background:var(--fc-${['a','b','ref'][i]});border-radius:50%"></i>`;return '<span style="display:inline-flex;align-items:center;gap:5px">'+symbol+name+'</span>';}).join('');return;
 }
 if(captions[f.preview]){lg.hidden=false;lg.textContent=captions[f.preview];}
}
