function mapLassoSketch(f,w){
 if(f.preview!=='map-lasso')return null;
 const g=data.western_europe;let s='<g data-shape-map-lasso>';
 g.countries.forEach(c=>s+=`<path data-country="${c.id}" d="${c.d}" fill="var(--fc-land)"/>`);
 g.countries.forEach(c=>s+=`<path data-country-outline="${c.id}" d="${c.d}" fill="none" stroke="var(--fc-bound)" stroke-width=".65"/>`);
 s+='<path data-lasso-area d="M145,63 C173,57 189,78 180,107 L168,165 Q145,185 128,163 L132,116Z" fill="var(--fc-a)" fill-opacity=".10" stroke="var(--fc-a)" stroke-width="1.3" stroke-dasharray="4 3"/>';
 g.locations.forEach((p,i)=>{s+=dot(p.x,p.y,7,i===2?'b':'a',i===2?.35:1)+txt(p.x+(i===2?14:-14),p.y+4,p.name,i===2?'text-anchor="start"':'text-anchor="end"');});
 return s+'</g>';
}

// Approved Map illustrations. Published geography, projected paths, synthetic business values.
function franceRegionReview(){
 return '<g data-france-closeup>'+data.france_regions.regions.map(r=>`<path data-france-region="${esc(r.id)}" d="${r.d}" fill="var(--fc-${r.id==='11'?'a':'ref'})" stroke="var(--fc-bg)" stroke-width=".9" stroke-linejoin="round" data-tooltip="${esc(r.name)}"/>`).join('')+'</g>';
}

function mapCardSketch(f,w){
 if(!['map','shape-map'].includes(data.visual)||!data.western_europe)return null;
 const lasso=mapLassoSketch(f,w);if(lasso!==null)return lasso;
 if(f.preview==='map-custom-shapes')return franceRegionReview();
 const k=f.preview;if(!k.startsWith('map-'))return null;
 const g=data.western_europe,conditional=k==='map-shape-conditional',selected=k==='map-filter',colors=['a','b','low'];
 let s='<g data-western-europe>';
 g.countries.forEach((c,i)=>s+=`<path data-country="${c.id}" d="${c.d}" fill="var(--fc-${conditional?['ref','b','land'][i%3]:selected&&c.id==='GBR'?'ref':'land'})"/>`);
 g.countries.forEach(c=>s+=`<path data-country-outline="${c.id}" d="${c.d}" fill="none" stroke="var(--fc-bound)" stroke-width=".65"/>`);
 {
  if(k==='map-reach')g.locations.forEach(p=>s+=`<path d="${p.reach}" fill="var(--fc-a)" fill-opacity=".12" stroke="var(--fc-a)" stroke-width=".8"/>`);
  g.locations.forEach((p,i)=>{
   const x=p.x,y=p.y,large=['map-cluster','map-pie'].includes(k),r=k==='map-size'?Math.sqrt(p.value)*1.3:large?15:7,color=k==='map-types'?colors[i]:k==='map-color'&&i===1?'low':'a',opacity=selected&&i!==0?.25:1;
   if(k==='map-icons')s+=featureIcon(x,y,['building-2','wrench','globe'][i]);
   else s+=dot(x,y,r,k==='map-pie'?'b':color,opacity);
   if(k==='map-cluster')s+=txt(x,y+4,p.count,'text-anchor="middle" style="fill:var(--fc-bg);font-weight:600"');
   if(k==='map-pie'){const ratio=[.65,.45,.8][i],a=ratio*Math.PI*2-Math.PI/2;s+=`<path d="M${x},${y} L${x},${y-r} A${r},${r} 0 ${ratio>.5?1:0},1 ${x+r*Math.cos(a)},${y+r*Math.sin(a)} Z" fill="var(--fc-a)"/>`;}
   const anchor=i===2?'start':'end',lx=x+(i===2?1:-1)*(r+7),label=['map-pie','map-size'].includes(k)?p.value+' '+(data.preview_data.unit||'sales ($k)'):k==='map-color'?[110,82,105][i]+'%':p.name;
   s+=txt(lx,y+4,label,`text-anchor="${anchor}"`);
  });
 }
 return s+'</g>';
}

function mapCardLegend(f,lg){
 if(!['map','shape-map'].includes(data.visual)||!data.western_europe)return;
 const captions={'map-lasso':'Draw an area around locations','map-custom-shapes':'Metropolitan France - 13 regions','map-cluster':'Numbers are location-node counts','map-reach':'Illustrative radius: 500 km','map-filter':data.visual==='shape-map'?'Built-in World shapes · United Kingdom selected':'United Kingdom selected · related sales $95k'};
 if(captions[f.preview]){lg.hidden=false;lg.textContent=captions[f.preview];}
}
function mapCardSource(root){
 if(!['map','shape-map'].includes(data.visual)||!data.western_europe)return;
 if(data.visual==='shape-map'){root.querySelector('.fc-map-source').innerHTML='Illustrative Western Europe basemaps: <a href="https://www.naturalearthdata.com/" target="_blank" rel="noopener noreferrer">Natural Earth</a> (public domain). Built-in boundaries and spatial results require native validation; no external shape layer is implied.';return;}
 root.querySelector('.fc-map-source').innerHTML='Western Europe basemaps: <a href="https://www.naturalearthdata.com/" target="_blank" rel="noopener noreferrer">Natural Earth</a> (public domain). France regional close-up: <a href="https://github.com/gregoiredavid/france-geojson" target="_blank" rel="noopener noreferrer">France GeoJSON</a>, from IGN/INSEE data. Regional emphasis and business values are illustrative.';
}
