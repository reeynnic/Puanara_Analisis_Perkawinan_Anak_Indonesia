'use strict';
/* Canvas choropleth. External geographic boundaries only; values remain original data. */
(()=> {
 const W=1050,H=430, left=25,right=1025,top=20,bottom=410;
 const project=([lon,lat])=>[left+(lon-94.5)/(141.5-94.5)*(right-left),top+(6.4-lat)/(6.4+11.4)*(bottom-top)];
 const colors=['#f6e3e4','#e8c6df','#cba6d8','#a77eb8','#79518e'];
 let paths=null;
 function init(){
   if(paths)return paths;
   paths=window.PUANARA_MAP.map(feature=>{
     const p=new Path2D();
     for(const poly of feature.coordinates)for(const ring of poly){
       if(!ring.length)continue;
       const [x,y]=project(ring[0]);p.moveTo(x,y);
       for(let i=1;i<ring.length;i++){const [x,y]=project(ring[i]);p.lineTo(x,y);}
       p.closePath();
     }
     return {name:feature.name,p};
   });
   return paths;
 }
 window.renderProvinceMap=(key,first,second,rows,onSelect,format,label)=>{
  const c=document.getElementById('map'),tip=document.getElementById('map-tooltip'); if(!c||!window.PUANARA_MAP)return;
  const ctx=c.getContext('2d'), entries=init(), values=new Map(rows.map(r=>[r.Provinsi,r[key]])), arr=[...values.values()],min=Math.min(...arr),max=Math.max(...arr);
  const shade=v=>colors[Math.min(4,Math.max(0,Math.floor((v-min)/(max-min||1)*5)))];
  let hover=null;
  const dark=document.body.classList.contains('dark');
  function draw(){
   ctx.clearRect(0,0,W,H);
   ctx.lineJoin='round';ctx.lineCap='round';
   for(const x of entries){ctx.fillStyle=shade(values.get(x.name));ctx.strokeStyle=dark?'#33283e':'#fff8ee';ctx.lineWidth=.8;ctx.fill(x.p,'evenodd');ctx.stroke(x.p);}
   for(const [name,color] of [[first,'#b74f72'],[second,'#50417e'],[hover,dark?'#fff3ea':'#3c263c']]){
     const x=entries.find(e=>e.name===name);if(x){ctx.lineWidth=2.3;ctx.strokeStyle=color;ctx.stroke(x.p);}
   }
  }
  function find(ev){const r=c.getBoundingClientRect(),x=(ev.clientX-r.left)*W/r.width,y=(ev.clientY-r.top)*H/r.height;return entries.find(e=>ctx.isPointInPath(e.p,x,y,'evenodd'))?.name;}
  c.onpointermove=ev=>{const name=find(ev);if(name!==hover){hover=name;draw();}c.style.cursor=name?'pointer':'default';if(name){tip.hidden=false;tip.textContent=name+' · '+format(values.get(name));const box=c.parentElement.getBoundingClientRect();tip.style.left=Math.max(5,Math.min(ev.clientX-box.left+12,box.width-tip.offsetWidth-5))+'px';tip.style.top=Math.max(5,ev.clientY-box.top-45)+'px';}else tip.hidden=true;};
  c.onpointerleave=()=>{hover=null;tip.hidden=true;draw();};
  c.onclick=ev=>{const name=find(ev);if(name)onSelect(name);};
  document.getElementById('map-min').textContent=format(min)+' (min)';
  document.getElementById('map-max').textContent=format(max)+' (maks)';
  const status=document.getElementById('map-selected');status.replaceChildren();
  for(const [name,suffix,cl] of [[first,'Pertama','first'],[second,'Pembanding','second']]){const x=document.createElement('span');x.className=cl;x.textContent=suffix+': '+name+' · '+format(values.get(name));status.appendChild(x);}
  draw();
 };
})();
