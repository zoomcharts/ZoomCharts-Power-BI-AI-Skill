// Approved Graph card geometry; fixtures illustrate mechanisms, not customer relationships.
function graphPeopleReview(){
 const nodes=[[180,25],[116,100],[244,100],[68,175],[164,175],[276,175]],edges=[[0,1],[0,2],[1,3],[1,4],[2,5]],names=data.preview_data.graph_node_labels||['Lead','Alex','Sam','Lee','Ari','Jo'],roles=['Director','Manager','Manager','Analyst','Analyst','Analyst'];
 let s='';
 edges.forEach(([a,b])=>s+=line(nodes[a][0],nodes[a][1]+34,nodes[b][0],nodes[b][1]-34));
 nodes.forEach(([x,y],i)=>{s+=`<g data-person-card="${esc(names[i])}"><rect x="${x-42}" y="${y-34}" width="84" height="68" rx="5" fill="var(--fc-soft)"/><image href="${data.person_card_image}" x="${x-11}" y="${y-28}" width="22" height="22"/>`+txt(x,y+9,names[i].length>10?names[i].slice(0,9)+'…':names[i],'text-anchor="middle" style="font-weight:600"'+(names[i].length>10?' data-tooltip="'+esc(names[i])+'"':''))+txt(x,y+25,roles[i],'text-anchor="middle" style="fill:var(--fc-muted)"')+'</g>';});
 return s;
}

function graphCardSketch(f,w){
 if(data.visual!=='graph')return null;
 if(f.preview==='graph-card')return graphPeopleReview();
 const k=f.preview;
 if(k==='graph-auras'){
  const left=[[61,74],[106,48],[132,110],[81,137]],right=[[235,50],[283,77],[257,134]];
  let s='<path data-cluster-aura="A" d="M44,69 C43,49 61,44 79,45 C90,24 113,23 132,34 C151,46 148,66 146,84 C165,105 155,132 135,139 C120,166 85,171 68,153 C40,151 32,130 36,112 C22,94 24,78 44,69Z" fill="var(--fc-a)" fill-opacity=".12"/><path data-cluster-aura="B" d="M218,28 C238,18 258,28 264,46 C292,44 313,58 309,83 C327,103 317,126 293,131 C287,154 264,165 244,151 C222,159 202,143 207,121 C189,106 191,79 208,68 C199,50 204,35 218,28Z" fill="var(--fc-b)" fill-opacity=".22"/>';
  [[left[0],left[1]],[left[1],left[2]],[left[2],left[3]],[left[0],left[3]],[right[0],right[1]],[right[1],right[2]],[left[2],right[2]]].forEach(([a,b])=>s+=line(...a,...b));
  left.forEach(([x,y])=>s+=dot(x,y,9,'a'));right.forEach(([x,y])=>s+=dot(x,y,9,'b'));
  return s+txt(92,190,'Group A','text-anchor="middle"')+txt(258,190,'Group B','text-anchor="middle"');
 }
 if(k==='graph-multiple-links'){
  let s='<defs><marker id="graph-review-arrow-a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><polygon points="0,0 8,4 0,8" fill="var(--fc-a)"/></marker><marker id="graph-review-arrow-b" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><polygon points="0,0 8,4 0,8" fill="var(--fc-b)"/></marker></defs>';
  s+=line(105,76,255,76,'a','stroke-width="2" marker-end="url(#graph-review-arrow-a)" data-directed-link="A-B"')+line(108,90,252,90,'a','stroke-width="2" marker-end="url(#graph-review-arrow-a)" data-directed-link="A-B"')+line(255,104,105,104,'b','stroke-width="2" marker-end="url(#graph-review-arrow-b)" data-directed-link="B-A"');
  s+=dot(84,90,24,'a')+dot(276,90,24,'b')+txt(84,95,'A','text-anchor="middle" style="fill:var(--fc-bg);font-weight:600"')+txt(276,95,'B','text-anchor="middle" style="fill:var(--fc-bg);font-weight:600"');
  return s+txt(180,48,'supplies + supports →','text-anchor="middle"')+txt(180,143,'← pays','text-anchor="middle"');
 }
 if(k==='graph-layout-radial'){
  const pts=[[105,100],[165,88],[226,119],[50,128],[46,91],[65,53],[107,32],[151,35],[187,30],[238,67],[284,75],[308,114],[288,153],[246,178],[204,165]],edges=[[0,1],[1,2],[0,3],[0,4],[0,5],[0,6],[1,7],[1,8],[2,9],[2,10],[2,11],[2,12],[2,13],[2,14]],degree=pts.map(()=>0);
  let s='';edges.forEach(([a,b])=>{degree[a]++;degree[b]++;s+=line(...pts[a],...pts[b]);});
  pts.forEach(([x,y],i)=>{s+=dot(x,y,i<3?16:11,i<3?'a':'b')+txt(x,y+4,degree[i],'text-anchor="middle" style="fill:var(--fc-bg);font-size:11.5px"');});
  return `<g data-radial-fans>${s}</g>`;
 }
 return null;
}

// Additional approved Graph options; Graph source/target bindings remain authoritative.
function graphAdditionalSketch(f,w){
 if(data.visual!=='graph'||!["graph-layout-big-data", "graph-layout-static", "graph-text", "graph-link-labels", "graph-size"].includes(f.preview))return null;
 const k=f.preview,nodes=[[180,35,0],[106,94,1],[254,94,1],[68,157,2],[164,157,2],[276,157,2]],edges=[[0,1],[0,2],[1,3],[1,4],[2,5]],names=['Firm','Sales','Support','Alex','Sam','Lee'],colors=['a','b','ref'];
 const disk=(x,y,r,c,extra='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="var(--fc-${c})" ${extra}/>`;
 if(k==='graph-layout-big-data'){
  const hubs=[[83,58],[273,55],[92,146],[267,147]],pts=[[180,98,0]];let s='';
  hubs.forEach(([x,y],i)=>{s+=line(180,98,x,y);pts.push([x,y,1]);for(let j=0;j<5;j++){const a=j*Math.PI*2/5,xx=x+32*Math.cos(a),yy=y+27*Math.sin(a);s+=line(x,y,xx,yy);pts.push([xx,yy,2]);}});
  pts.forEach(([x,y,group])=>s+=disk(x,y,group===0?13:group===1?9:5,colors[group]));return `<g data-graph-big-data>${s}</g>`;
 }
 let pts=nodes.map(p=>p.slice());

 if(k==='graph-layout-static')pts=[[95,48,0],[180,48,1],[265,48,1],[95,142,2],[180,142,2],[265,142,2]];
 const textNodes=k==='graph-text',sizing=k==='graph-size',linkLabels=k==='graph-link-labels',values=[100,60,40,35,25,40];
 let s='';
 edges.forEach(([a,b],i)=>{const [x1,y1]=pts[a],[x2,y2]=pts[b],dx=x2-x1,dy=y2-y1,length=Math.hypot(dx,dy),inset=textNodes?18:0,aa=[x1+dx/length*inset,y1+dy/length*inset],bb=[x2-dx/length*inset,y2-dy/length*inset];
  s+=line(...aa,...bb);
  if(linkLabels){const x=(x1+x2)/2,y=(y1+y2)/2;s+=`<rect x="${x-13}" y="${y-10}" width="26" height="18" rx="5" fill="var(--fc-soft)" data-link-label-background/>`+txt(x,y+4,[60,40,35,25,40][i],'text-anchor="middle" data-link-label');}
 });
 pts.forEach(([x,y,group],i)=>{
  if(textNodes){s+=`<g data-graph-text><rect x="${x-42}" y="${y-17}" width="84" height="34" rx="17" fill="var(--fc-soft)"/>`+txt(x,y+4,names[i],'text-anchor="middle"')+'</g>';return;}
  const radius=sizing?Math.sqrt(values[i])*2.1:11,color=sizing?colors[group]:'a';
  s+=disk(x,y,radius,color);
  if(sizing)s+=txt(x,y+4,values[i],`text-anchor="middle" style="fill:var(--fc-${group===0?'bg':'fg'});font-size:11.5px"`);
  const labelRadius=radius;
  if(!['graph-layout-dynamic','graph-layout-hierarchy','graph-layout-static'].includes(k)){
   if(group===0)s+=txt(x,y-labelRadius-8,names[i],'text-anchor="middle"');
   else if(group===1)s+=txt(x+(i===1?-1:1)*(labelRadius+8),y+4,names[i],i===1?'text-anchor="end"':'text-anchor="start"');
   else s+=txt(x,y+labelRadius+19,names[i],'text-anchor="middle"');
  }
 });
 if(k==='graph-layout-static')s+=featureIcon(310,23,'pin',19);
 return `<g data-graph-treatment="${k}">${s}</g>`;
}
function graphAdditionalLegend(f,lg){
 if(data.visual!=='graph'||!["graph-layout-big-data", "graph-layout-static", "graph-text", "graph-link-labels", "graph-size"].includes(f.preview))return;
 const captions={'graph-layout-dynamic':'Dynamic layout','graph-layout-big-data':'Big Data Dynamic layout','graph-layout-hierarchy':'Hierarchy layout','graph-layout-radial':'Radial category branches','graph-layout-static':'Static layout · manual positions','graph-link-labels':'Numeric or textual link labels','graph-size':'Node size encodes its value','graph-text':'Compact text-only nodes'};
 if(captions[f.preview]){lg.hidden=false;lg.textContent=captions[f.preview];}
}

