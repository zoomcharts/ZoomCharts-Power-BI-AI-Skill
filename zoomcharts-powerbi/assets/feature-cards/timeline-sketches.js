// Approved Timeline examples and local exploration demo; not a native Power BI runtime.
function renderTimelineExploration(f,box){
 if(!['timeline','timeseries'].includes(data.visual)||f.preview!=='time')return false;
 const state=box._timeExplore||(box._timeExplore={month:null,range:null,drag:null});
 const day=86400000,months=['Jan','Feb','Mar','Apr'],values=[60,90,75,105],domain=()=>state.month===null?[Date.UTC(2025,0,1),Date.UTC(2025,3,1)]:[Date.UTC(2025,state.month,1),Date.UTC(2025,state.month+1,0)];
 const label=ms=>new Intl.DateTimeFormat('en-GB',{day:'2-digit',month:'short',timeZone:'UTC'}).format(new Date(ms));
 const rangeText=()=>state.range?label(state.range[0])+' – '+label(state.range[1]):'Drag on the X axis to select a period';
 function paint(){
  const [first,last]=domain(),x=ms=>52+(ms-first)/(last-first)*256;
  const rows=state.month===null?months.map((m,i)=>({date:Date.UTC(2025,i,1),value:values[i]})):(()=>{const count=new Date(last).getUTCDate(),weights=Array.from({length:count},(_,i)=>1+(i*3%5)),total=weights.reduce((a,b)=>a+b,0);return weights.map((v,i)=>({date:first+i*day,value:v/total*values[state.month]}));})();
  state.visibleValues=rows.map(r=>r.value);
  const maximum=Math.max(...rows.map(r=>r.value)),scale=88/maximum;
  let s=txt(state.month===null?20:141,24,state.month===null?'Months · 2025':months[state.month]+' 2025 · days');
  if(state.range){const a=x(state.range[0]),b=x(state.range[1]);s+=`<rect data-time-selected-window x="${a}" y="48" width="${Math.max(1,b-a)}" height="104" fill="var(--fc-ref)" fill-opacity=".25"/>`;}
  rows.forEach((r,i)=>{const width=state.month===null?26:Math.min(7,220/rows.length),height=r.value*scale;
   s+=`<rect data-explore-column="${i}" x="${x(r.date)-width/2}" y="${152-height}" width="${width}" height="${height}" rx="2" fill="var(--fc-a)" data-tooltip="${esc(label(r.date)+(state.month===null?' · click for days':''))}"/>`;
  });
  const a=state.range?x(state.range[0]):104,b=state.range?x(state.range[1]):218;
  s+=`<rect data-time-axis-band x="32" y="159" width="296" height="36" rx="4" fill="var(--fc-soft)"/><rect data-time-axis-selection x="${a}" y="159" width="${Math.max(1,b-a)}" height="36" rx="3" fill="var(--fc-ref)" fill-opacity=".6"/>`;
  const ticks=state.month===null?rows.map(r=>r.date):[1,8,15,22,new Date(last).getUTCDate()].map(d=>Date.UTC(2025,state.month,d));
  ticks.forEach(d=>s+=txt(x(d),177,label(d),'text-anchor="middle" data-explore-date'));
  s+=line(a,197,b,197,'a','stroke-width="1.5" data-axis-drag-cue')+line(a,193,a,201,'a')+line(b,193,b,201,'a');
  s+=txt(180,232,rangeText(),'text-anchor="middle" data-selected-period');
  if(state.month===null){const cx=x(rows[1].date)+6,cy=152-rows[1].value*scale+13;
   s+=`<g data-month-click-cue>`+line(cx-9,cy-5,cx-14,cy-8,'low','stroke-width="1.7"')+line(cx-2,cy-11,cx-4,cy-17,'low','stroke-width="1.7"')+`<foreignObject x="${cx}" y="${cy}" width="27" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="fc-click-pointer"><i data-lucide="mouse-pointer-2" aria-hidden="true"></i></div></foreignObject></g>`;
   s+=txt(180,48,'Click a month column → days','text-anchor="middle"');
  }
  box.classList.add('time-exploration-preview');
  box.innerHTML=`<svg viewBox="0 0 360 250" role="img" aria-label="Illustrative ${data.visual==='timeseries'?'TimeSeries':'Timeline'}: click month columns for days; drag along the date axis to select a period">${s}</svg>`;
  if(state.month!==null){const back=document.createElement('button');back.type='button';back.className='time-return-months';back.textContent='← Months';back.onclick=()=>{state.month=null;state.range=null;paint();};box.append(back);}
  if(state.month===null)rows.forEach((r,i)=>{const button=document.createElement('button'),height=r.value*scale;button.type='button';button.className='time-month-hit';button.setAttribute('aria-label','Drill into '+months[i]+' 2025 days');button.style.cssText=`left:${(x(r.date)-15)/360*100}%;top:${(152-height)/250*100}%;width:${30/360*100}%;height:${height/250*100}%;`;button.onclick=()=>{state.month=i;state.range=null;paint();};box.append(button);});
  const accessible=document.createElement('div');accessible.className='time-range-accessibility';
  accessible.innerHTML='<label>Period start<input type="date" aria-label="Period start"></label><label>Period end<input type="date" aria-label="Period end"></label>';
  const iso=ms=>new Date(ms).toISOString().slice(0,10),inputs=accessible.querySelectorAll('input');
  inputs.forEach((input,i)=>{input.min=iso(first);input.max=iso(last);input.value=iso(state.range?state.range[i]:i?last:first);input.onchange=()=>{const dates=[...inputs].map(e=>Date.parse(e.value));if(dates.every(Number.isFinite)&&dates[0]<=dates[1]){state.range=dates;paint();}};});box.append(accessible);
  const legend=box.parentElement.querySelector('.fc-legend');legend.hidden=true;
  if(globalThis.lucide)lucide.createIcons({icons:lucide.icons||lucide,root:box,attrs:{width:24,height:24}});
 }
 const pixel=e=>{const r=box.getBoundingClientRect();return {x:(e.clientX-r.left)/r.width*360,y:(e.clientY-r.top)/r.height*250};};
 const dateAt=x=>{const [first,last]=domain();return first+Math.round(Math.max(0,Math.min(1,(x-52)/256))*(last-first)/day)*day;};
 if(!box._timeExploreAttached){
  box._timeExploreAttached=true;
  box.addEventListener('pointerdown',e=>{const p=pixel(e);if(p.y<158||p.y>204||p.x<32||p.x>328||e.target.closest('button,input'))return;e.preventDefault();state.drag=dateAt(p.x);state.range=[state.drag,state.drag];box.setPointerCapture(e.pointerId);paint();});
  box.addEventListener('pointermove',e=>{if(state.drag===null)return;const d=dateAt(pixel(e).x);state.range=[Math.min(d,state.drag),Math.max(d,state.drag)];paint();});
  const finish=e=>{if(state.drag===null)return;state.drag=null;if(box.hasPointerCapture(e.pointerId))box.releasePointerCapture(e.pointerId);paint();};
  box.addEventListener('pointerup',finish);box.addEventListener('pointercancel',finish);
 }
 paint();return true;
}

function timelineCardSketch(f,w){
 if(!['timeline','timeseries'].includes(data.visual))return null;
 const k=f.preview;if(!['overlap','mixed','stack','threshold','time','reference-series','lollipop','clustered'].includes(k))return null;
 const pv=data.preview_data,custom=!!pv.rows,defaultDates=[Date.UTC(2025,0,1),Date.UTC(2025,1,1),Date.UTC(2025,2,1),Date.UTC(2025,3,1)],rows=pv.rows||[60,90,75,105].map((value,i)=>({label:new Date(defaultDates[i]).toISOString().slice(0,10),value}));
 const order=rows.map((r,i)=>({r,i,ms:/^\d{4}-\d{2}-\d{2}(?:T|$)/.test(r.label)?Date.parse(r.label):NaN})),dated=order.every(p=>Number.isFinite(p.ms));if(dated)order.sort((a,b)=>a.ms-b.ms);
 const dates=dated?order.map(p=>p.ms):null,labels=dated?dates.map(ms=>new Intl.DateTimeFormat('en-GB',{day:'2-digit',month:'short',timeZone:'UTC'}).format(new Date(ms))):order.map(p=>p.r.label),xs=order.map((p,i)=>dates&&dates.at(-1)!==dates[0]?52+(p.ms-dates[0])/(dates.at(-1)-dates[0])*(w-104):52+i/(order.length-1)*(w-104));
 const actual=order.map(p=>p.r.value),reference=custom?(pv.reference_values?order.map(p=>pv.reference_values[p.i]):null):[80,70,90,95],second=custom?(pv.secondary_values?order.map(p=>pv.secondary_values[p.i]):null):[39,59,49,68],lineValues=custom?second:[76,58,98,84],base=152,shared=pv.secondary_axis==='shared',maximum=Math.max(...actual,...(['overlap','reference-series','lollipop'].includes(k)&&reference?reference:[]),...((k==='clustered'||k==='mixed'&&shared)&&second?second:[]),1),scale=custom?100/maximum:.85,secondaryScale=custom?(shared?scale:100/Math.max(...(second||[]),1)):.85;
 const year=dated?[...new Set(dates.map(ms=>new Date(ms).getUTCFullYear()))].join('–'):'';
 const column=(x,value,width,color,attrs='')=>`<rect x="${x-width/2}" y="${base-value*scale}" width="${width}" height="${value*scale}" rx="2" fill="var(--fc-${color})" ${attrs}/>`;
 let s='';
 if(k==='mixed'&&!custom)s+=`<polygon data-timeline-area points="${xs[0]},${base} ${xs.map((x,i)=>`${x},${base-second[i]*scale}`).join(' ')} ${xs.at(-1)},${base}" fill="var(--fc-ref)" fill-opacity=".6"/>`;
 if(k==='time')s+=`<rect data-time-window x="${xs[1]-24}" y="32" width="48" height="${base-32}" rx="4" fill="var(--fc-ref)" fill-opacity=".4"/>`;
 actual.forEach((v,i)=>{const x=xs[i];
  if(k==='overlap')s+=(reference?column(x,reference[i],34,'ref'):'')+column(x,v,18,'a');
  else if(k==='stack'&&second){
   const unit=custom?100/Math.max(...actual.map((n,j)=>n+second[j]),1):scale*.65;
   s+=`<rect x="${x-13}" y="${base-v*unit}" width="26" height="${v*unit}" rx="2" fill="var(--fc-a)"/><rect x="${x-13}" y="${base-(v+second[i])*unit}" width="26" height="${second[i]*unit}" rx="2" fill="var(--fc-b)"/>`;
  }
  else if(k==='clustered'&&second)s+=column(x-8,v,12,'a')+column(x+8,second[i],12,'b');
  else s+=column(x,v,k==='lollipop'?8:26,k==='mixed'?'b':'a');
  if(k==='reference-series'&&reference)s+=line(x-17,base-reference[i]*scale,x+17,base-reference[i]*scale,'low','stroke-width="2.5" data-date-reference');
  if(k==='lollipop'&&reference)s+=`<circle data-date-reference-marker cx="${x}" cy="${base-reference[i]*scale}" r="5" fill="var(--fc-bg)" stroke="var(--fc-a)" stroke-width="2.5"/>`;
  s+=txt(x,175,labels[i].length>11?labels[i].slice(0,10)+'…':labels[i],'text-anchor="middle" data-date-tick'+(custom?' data-tooltip="'+esc(labels[i])+'"':'' ));
 });
 if(k==='mixed'&&lineValues){
  s+=`<polyline points="${xs.map((x,i)=>`${x},${base-lineValues[i]*secondaryScale}`).join(' ')}" fill="none" stroke="var(--fc-a)" stroke-width="2.5"/>`;
  xs.forEach((x,i)=>s+=dot(x,base-lineValues[i]*secondaryScale,3.5,'a'));
 }
 if(custom&&(['overlap','reference-series','lollipop'].includes(k)&&!reference||['mixed','stack','clustered'].includes(k)&&!second))s+=txt(20,25,'Add supporting series values');
 if(k==='threshold')s+=line(22,base-80*scale,w-22,base-80*scale,'a','stroke-width="1.7" stroke-dasharray="5 4"')+txt(w-20,29,'Threshold: 80','text-anchor="end"');
 if(k==='time')s+=txt(20,21,'Monthly view')+txt(w-20,21,'Zoom to a shorter period','text-anchor="end"');
 return `<g data-timeline-review="${k}">${s}`+txt(w/2,198,year,'text-anchor="middle" style="fill:var(--fc-muted)"')+'</g>';
}

function timelineCardLegend(f,lg){
 if(!['timeline','timeseries'].includes(data.visual))return;
 const pv=data.preview_data,labels=pv.series_labels||['Series A','Series B'],captions={'mixed':pv.rows?(labels[0]+' · '+labels[1]+(pv.secondary_axis==='shared'?' | Shared scale: '+(pv.unit||'values'):' | Secondary axis: '+(pv.secondary_unit||'example units'))):'Columns · Series A | Area · Series B | Line · Series C','reference-series':'Actual · Date reference','lollipop':'Actual · Reference marker'};
 if(captions[f.preview]){lg.hidden=false;lg.textContent=captions[f.preview];}
 if(['clustered','stack'].includes(f.preview)){lg.hidden=false;lg.innerHTML=labels.map((name,i)=>'<span style="display:inline-flex;align-items:center;gap:5px"><i aria-hidden="true" style="width:7px;height:7px;border-radius:50%;background:var(--fc-'+(i?'b':'a')+')"></i>'+esc(name)+'</span>').join('');}
}
