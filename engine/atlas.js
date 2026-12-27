const $=id=>document.getElementById(id), {places}=DB, scenes=places.filter(p=>p.v);
const clamp=(a,b,c)=>Math.max(b,Math.min(c,a)),rad=Math.PI/180;
const scene=$("scene"),map=$("map"),ctx=map.getContext("2d"),globe=$("globe"),fallback=$("fallback");
let mode="pano",current=places[0],focused=current,group="*",query="",angle=0,tilt=0,fov=54,zoom=1,cx=0,cz=-25;
let panImage=null,panKey="",inView=[],labelOn=true,xm,zm,timer=0,scale=1,width=0,height=0,redraw=0;
let gl=null,drawSphere=()=>{},sendPhoto=()=>{};
const aerial=new Image();aerial.onload=()=>paint();aerial.src="previews/campus.webp";
function setupSphere(){
 gl=globe.getContext("webgl",{antialias:false,alpha:false,preserveDrawingBuffer:false});
 if(!gl)throw new Error("webgl");
 const program=gl.createProgram();
 function shader(type,source){
  const piece=gl.createShader(type);gl.shaderSource(piece,source);gl.compileShader(piece);
  if(!gl.getShaderParameter(piece,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(piece));
  gl.attachShader(program,piece);
 }
 shader(gl.VERTEX_SHADER,"attribute vec2 p; varying vec2 uv;void main(){uv=p;gl_Position=vec4(p,0.,1.);}");
 shader(gl.FRAGMENT_SHADER,`precision highp float;
 varying vec2 uv; uniform sampler2D tex; uniform vec4 eye;
 void main(){
 float s=sin(eye.x),c=cos(eye.x),t=sin(eye.y),h=cos(eye.y);
 vec3 ray=normalize(vec3(s*h,t,-c*h)+uv.x*eye.z*vec3(c,0.,s)+uv.y*eye.w*vec3(-s*t,h,c*t));
 vec2 xy=vec2(0.5+atan(ray.x,-ray.z)*0.15915494309,0.5-asin(clamp(ray.y,-1.,1.))*0.31830988618);
 gl_FragColor=texture2D(tex,xy);
 }`);
 gl.linkProgram(program);if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw new Error("link");
 gl.useProgram(program);
 const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);
 gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
 const pos=gl.getAttribLocation(program,"p");gl.vertexAttribPointer(pos,2,gl.FLOAT,false,0,0);gl.enableVertexAttribArray(pos);
 const tex=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tex);
 for(let key of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,key,gl.CLAMP_TO_EDGE);
 for(let key of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,key,gl.LINEAR);
 const eye=gl.getUniformLocation(program,"eye");
 sendPhoto=im=>{gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im)};
 drawSphere=()=>{
  if(!panImage)return;
  const p=Math.tan(fov*rad/2);
  gl.viewport(0,0,globe.width,globe.height);
  gl.uniform4f(eye,angle*rad,tilt*rad,p*width/height,p);
  gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
 }
}
function setupFallback(){
 globe.hidden=true;fallback.hidden=false;
 let data,sx,sy,prev;
 const con=fallback.getContext("2d");
 sendPhoto=im=>{
   const buf=document.createElement("canvas");sx=buf.width=im.width;sy=buf.height=im.height;
   const c=buf.getContext("2d");c.drawImage(im,0,0);
   data=new Uint32Array(c.getImageData(0,0,sx,sy).data.buffer);
 };
 drawSphere=()=>{
    if(!panImage||!data)return;
    let w=Math.min(1010,width),h=Math.round(height*w/width);
    if(fallback.width!==w||fallback.height!==h){fallback.width=w;fallback.height=h}
    const c=Math.cos(angle*rad),s=Math.sin(angle*rad),t=Math.sin(tilt*rad),k=Math.cos(tilt*rad),r=2*Math.tan(fov*rad*.5)/h;
    const im=con.createImageData(w,h),a=new Uint32Array(im.data.buffer);
    let j=0;
    for(let y=0;y<h;y++){
      const py=(h/2-y)*r,dy=t+py*k,z=k-py*t;
      for(let x=0;x<w;x++){
        const px=(x-w/2)*r;
        const u=Math.floor(sx*(.5+Math.atan2(s*z+c*px,c*z-s*px)/(Math.PI*2)));
        const v=Math.floor(sy*(.5-Math.asin(clamp(dy/Math.sqrt(1+px*px+py*py),-1,1))/Math.PI));
        a[j++]=data[clamp(v,0,sy-1)*sx+clamp(u,0,sx-1)];
      }
    }
    con.putImageData(im,0,0)
 }
}
try{setupSphere()}catch(e){setupFallback()}
function paint(){
 if(!redraw)redraw=requestAnimationFrame(()=>{redraw=0;if(mode==="pano")drawSphere();else drawMap()})
}
function resize(){
 width=scene.clientWidth;height=scene.clientHeight;
 const ratio=Math.min(2,window.devicePixelRatio||1);
 for(let el of [map,globe]){
   el.width=Math.round(width*ratio);el.height=Math.round(height*ratio)
 }
 ctx.setTransform(ratio,0,0,ratio,0,0);paint();
}
function flash(msg){clearTimeout(timer);$("toast").textContent=msg;$("toast").hidden=false;timer=setTimeout(()=>$("toast").hidden=true,2400)}
function coords(el){return 'X '+el.c[0]+'    Y '+el.c[1]+'    Z '+el.c[2]}
function homePano(){angle=current.c[3]+180;tilt=clamp(-current.c[4],-75,75);fov=current.v==="a011"?39:current.v==="v140"?clamp(2*Math.atan(.731*height/width)/rad,39,93):(width/height<.85?82:current.v==="v021"?74:current.v==="v010"?55:57);paint()}
function panoLoad(){
 const tag=current.v;homePano();
 $("wrapper").style.backgroundImage="url('previews/routes/"+tag+".jpg')";
 if(tag===panKey&&panImage){paint();return;}
 panImage=null;panKey=tag;globe.style.opacity=fallback.style.opacity="0";
 $("statusText").textContent="正在打开本地全景";
 const src=document.createElement("script");
 src.src="previews/scene/"+tag+".js";
 src.onerror=()=>{src.remove();if(tag===panKey)$("statusText").textContent="全景文件未找到，显示定格画面"};
 src.onload=()=>src.remove();document.head.appendChild(src);
}
window.receiveView=(key,url)=>{
 if(key!==panKey)return;
 const im=new Image();
 im.onload=()=>{
    if(key!==panKey)return;
    panImage=im;sendPhoto(im);paint();
    globe.style.opacity=fallback.style.opacity="1";
    if(mode==="pano")$("statusText").textContent=current.air?"空中坐标 · 传送前先开启飞行":"拖动环视 · 滚轮缩放";
 };
 im.src=url;
};
const xpix=x=>width*.5+(x-cx)*scale, zpix=z=>height*.5+(z-cz)*scale;
function homeMap(full=false){
 cx=full?189:current.x;cz=full?-192:current.z;
 zoom=full?.97:Math.max(2.7,Math.min(zoom,8));paint();
}
function path(points){
 ctx.beginPath();for(const [x,z] of points)ctx.lineTo(xpix(x),zpix(z));ctx.closePath()
}
function marker(p,active){
 const x=xpix(p.x),y=zpix(p.z);
 ctx.beginPath();ctx.arc(x,y,active?7:4,0,2*Math.PI);ctx.fillStyle=active?"#782066":"#fdf8e9";ctx.fill();
 ctx.lineWidth=active?2.4:2;ctx.strokeStyle=active?"white":"#702861";ctx.stroke()
}
function drawMap(){
 scale=zoom*Math.min(width/2176,height/2560);
 ctx.clearRect(0,0,width,height);
 if(aerial.complete&&aerial.naturalWidth)ctx.drawImage(aerial,xpix(-896),zpix(-1472),2176*scale,2560*scale);
 ctx.strokeStyle="#6b326585";ctx.lineWidth=1.3;ctx.setLineDash([4,5]);
 for(const border of DB.border){path(border);ctx.stroke()}ctx.setLineDash([]);
 if(current.foot){path(current.foot);ctx.fillStyle="#a1267b50";ctx.fill();ctx.strokeStyle="#6f2157";ctx.lineWidth=2;ctx.stroke()}
 const used=[];inView=[];
 const visible=p=>xpix(p.x)>0&&xpix(p.x)<width&&zpix(p.z)>0&&zpix(p.z)<height;
 const visibleSites=scenes.filter(visible);
 for(let p of visibleSites)marker(p,false);
 ctx.font='600 12px "Microsoft YaHei",sans-serif';ctx.textAlign="center";ctx.textBaseline="middle";
 const keyNames=new Set(['求真书院正门','西馆内院门','北馆正门','北体育馆','澜园 · 街面','二校门','大礼堂','清华学堂','中央主楼','工字厅','临漪榭','艺术博物馆','西校门','紫荆操场','北门','南门','西大操场','东大操场','综合体育馆','清华天文台','老图书馆','凯风楼','苏世民书院','W 楼','东南门','李兆基科技大楼','新清华学堂']);
 function title(p,isFocus){
    const label=p.t,x=xpix(p.x),z=zpix(p.z),y=z-(p.v?19:14),w=ctx.measureText(label).width+14,h=23;
    const area=[x-w/2-3,y-h/2-3,x+w/2+3,y+h/2+3];
    if(!isFocus&&(area[0]<5||area[2]>width-4||area[1]<3||area[3]>height-4||used.some(q=>area[0]<q[2]&&area[2]>q[0]&&area[1]<q[3]&&area[3]>q[1])))return;
    used.push(area);inView.push([p,area]);
    ctx.beginPath();ctx.roundRect(x-w/2,y-h/2,w,h,5);
    ctx.fillStyle=isFocus?"#68245e":p.v?"#fffdf3ed":"#fffdf3d9";ctx.fill();
    ctx.fillStyle=isFocus?"white":p.v?"#62205a":"#413845";ctx.fillText(label,x,y+.3);
 }
 if(visible(current)){marker(current,true);title(current,true)}
 if(labelOn){
    for(const p of visibleSites)if(p!==current&&keyNames.has(p.t))title(p,false);
    if(zoom>1.9)for(const p of visibleSites)if(p!==current&&!keyNames.has(p.t))title(p,false);
    if(zoom>3.8)for(const p of places)if(!p.v&&visible(p)&&p!==current&&!p.hi&&(!p.lift||zoom>9)&&(!(p.room||p.study)||zoom>14))title(p,false);
    if(zoom>4.5){
        for(let [name,x,z,a] of DB.roads){
            if(!visible({x,z}))continue;
            ctx.save();ctx.translate(xpix(x),zpix(z));ctx.rotate(a);
            ctx.font='500 12px "Microsoft YaHei"';ctx.fillStyle="#ffffff";ctx.strokeStyle="#39323a";ctx.lineWidth=3;ctx.strokeText(name,0,0);ctx.fillText(name,0,0);ctx.restore()
        }
    }
 }
 const m=[500,200,100,50,20,10,5].find(x=>x*scale<=120)||5;
 $("bar").style.width=m*scale+"px";$("scale").firstElementChild.textContent=m+" 米";
}
function nearest(p){if(p.view){let exact=scenes.find(q=>q.v===p.view);if(exact)return exact}let b=scenes[0],d=Infinity;for(let q of scenes){const v=(p.x-q.x)**2+(p.z-q.z)**2+(p.c?16*(p.c[1]-q.c[1])**2:0);if(v<d){d=v;b=q}}return b}
function updateInfo(){
 $("title").textContent=current.t;$("position").textContent=coords(current);
 $("district").textContent=current.a+"    /    "+String(scenes.indexOf(current)+1).padStart(2,'0')+" · "+scenes.length;
 $("spotName").textContent=current.t;$("classLabel").textContent=current.a+(current.inside?"":" · 周边");
 $("cardDesc").textContent=(current.h?'模型约 '+current.h+' 米高 · ':'')+coords(current);
 $("spotPhoto").hidden=!current.v&&!current.photo&&!current.room&&!current.study;
 if(current.study)$("spotPhoto").src="previews/classrooms/"+current.study+".jpg";
 if(current.room)$("spotPhoto").src="previews/rooms/"+current.room+".jpg";
 if(current.photo)$("spotPhoto").src="previews/doors/"+current.photo+".jpg";
 if(current.bird)$("cardDesc").textContent+=" · 俯看，先开启飞行";
 const link=$('detailLink');link.hidden=!current.b&&!current.room;
 link.href=current.b?"catalog.html#b"+String(current.b).padStart(3,'0'):"routes.html#qz/"+current.room;
 link.textContent=current.b?"查看各入口与资料 →":"查看房间所在楼层与路线 →";
 if(current.v)$("spotPhoto").src="previews/routes/"+current.v+".jpg";
 if(current.study){link.hidden=false;link.href="routes.html#"+current.sector+"/"+encodeURIComponent(current.code);link.textContent="查看教室路线与校方实景 →"}
 if(current.lift){link.hidden=false;link.href="lifts.html#"+current.lift;link.textContent=current.why+" · 电梯位置与楼层 →"}
 $("see").lastChild.nodeValue=current.v?"查看全景":"附近全景";
}
function pick(p,how,reset=true){
 current=p;mode=how||(p.v?"pano":"map");
 if(mode==="pano"&&!p.v)current=nearest(p);
 const world=mode==="pano";
 if(world&&!query&&group!=="all"&&group!==current.a&&((current.air&&group!=="air")||(!current.air&&group!=="*"))){
   group=current.air?"air":"*";$("group").value=group;fillList();
 }
 $("sphere").setAttribute("aria-pressed",String(world&&!current.air));$("fly").setAttribute("aria-pressed",String(world&&!!current.air));$("plan").setAttribute("aria-pressed",String(!world));
 for(const k of ["wrapper","info","shade"])$(k).hidden=!world;
 for(const k of ["map","mapcard","scale","names"])$(k).hidden=world;
 $("side").classList.remove("open");
 $("status").querySelector("use").setAttribute("href",world?"#wide":"#place");
 $("statusText").textContent=world?(current.air?"空中坐标 · 传送前先开启飞行":"拖动环视 · 滚轮缩放"):"上方近北 · 点击建筑查坐标";
 $("center").title=world?"回到默认视角":"显示整个校园";
 updateInfo();
 if(world)panoLoad();
 else if(reset)homeMap(!p.v?false:zoom<1.5);
 else paint();
 for(const li of document.querySelectorAll(".row")){
   const selected=places[li.dataset.idx]===current;
   li.classList.toggle("active",selected);
   if(selected)li.scrollIntoView({block:"nearest"})
 }
}
function chooseMap(mx,my){
 const clicked=inView.find(([p,[l,u,r,b]])=>mx>=l&&mx<=r&&my>=u&&my<=b);
 if(clicked)return pick(clicked[0],"map",false);
 const x=cx+(mx-width/2)/scale,z=cz+(my-height/2)/scale;
 let pt=nearest({x,z});
 if(Math.hypot(pt.x-x,pt.z-z)*scale<=12)return pick(pt,"map",false);
 for(let p of places){
    if(!p.foot)continue;
    let inside=false,a=p.foot;
    for(let i=0,j=a.length-1;i<a.length;j=i++){
        if(((a[i][1]>z)!=(a[j][1]>z))&&x<(a[j][0]-a[i][0])*(z-a[i][1])/(a[j][1]-a[i][1])+a[i][0])inside=!inside;
    }
    if(inside)return pick(p,"map",false);
 }
 let best=Infinity;
 for(let q of places){let d=Math.hypot(q.x-x,q.z-z);if(d<best){best=d;pt=q}}
 if(best<63||best*scale<25)pick(pt,"map",false);
}
function step(dir){
 let list=group==="*"?scenes.filter(p=>!p.air):group==="air"?scenes.filter(p=>p.air):group==="all"?scenes:scenes.filter(p=>p.a===group);
 if(!list.includes(current))list=scenes;
 pick(list[(list.indexOf(current)+list.length+dir)%list.length],"pano");
}
function copy(){
 const [x,y,z,yaw,pitch]=current.c;
 const cmd=current.study?"/function qinghua:study/"+current.study:current.lift?"/function qinghua:lift/"+current.lift:"/tp @s "+[x+.5,y,z+.5,yaw,pitch].join(" ");
 const backup=()=>{
  const t=document.createElement("textarea");t.value=cmd;t.style.position="fixed";t.style.left="-10000px";
  scene.appendChild(t);t.focus();t.select();let ok=false;try{ok=document.execCommand("copy")}catch(e){}
  t.remove();if(ok)flash("已复制，回游戏按 T 后粘贴");else prompt("复制这条传送命令",cmd)
 };
 if(navigator.clipboard?.writeText)navigator.clipboard.writeText(cmd).then(()=>flash("已复制，回游戏按 T 后粘贴"),backup);else backup()
}
function fillList(){
 const list=$("locations");list.replaceChildren();
 const cleaned=t=>t.replace(/学生公寓|学生宿舍|公寓|宿舍/g,"").replace(/[\s号楼区]/g,"").toLowerCase();
 const q=cleaned(query);
 const results=places.filter(p=>{
   if(query){
     const text=[p.t,p.alias||"",p.a||"",p.study?(p.a+p.code):""].join(" ");
     if(/^#\d+$/.test(query))return p.b===Number(query.slice(1));
     if(/^(LG|G)\d{3}C?$/i.test(query))return p.room===query.toUpperCase()||p.t===query.toUpperCase();
     return text.toLowerCase().includes(query.toLowerCase())||q&&cleaned(text).includes(q)
   }
   if(group==="buildings")return !!p.b;
   if(group==="rooms")return !!p.room;
   if(group==="study")return !!p.study;
   if(group==="lifts")return !!p.lift;
   if(!p.v&&p.t==="未标名建筑")return false;
   return group==="all"||(!!p.v&&((group==="*"&&!p.air)||(group==="air"&&p.air)||group===p.a))
 });
 $("amount").textContent=results.length+" 个地点";
 if(!results.length){const li=document.createElement("li");li.className="empty";li.textContent="没找到该地点，可换一个简称。";list.append(li);return}
 let last="";const frag=document.createDocumentFragment();
 for(const p of results){
   const cat=p.v?p.a:p.lift?"电梯":p.study?p.a:p.room?"水磨园区房间":p.b?"建筑与构筑物":"园中景物";
   if(cat!==last){const h=document.createElement("li");h.className="group";h.textContent=cat;frag.append(h);last=cat}
   const li=document.createElement("li"),bt=document.createElement("button");
   bt.dataset.idx=places.indexOf(p);bt.className="row"+(p===current?" active":"");
   if(p.v||p.photo||p.room||p.study){const img=new Image();img.loading="lazy";img.alt="";img.src=p.study?"previews/classrooms/"+p.study+".jpg":p.room?"previews/rooms/"+p.room+".jpg":p.v?"previews/routes/"+p.v+".jpg":"previews/doors/"+p.photo+".jpg";bt.append(img)}
   else{const pin=document.createElement("span");pin.className="dot";pin.innerHTML='<svg><use href="#place"/></svg>';bt.append(pin)}
   const a=document.createElement("div"),nm=document.createElement("b"),sm=document.createElement("small");
   nm.textContent=p.t;sm.textContent=(p.v?"360°   ·   ":p.a+"  ·  ")+"X "+p.x+"    Z "+p.z;
   a.append(nm,sm);bt.append(a);bt.insertAdjacentHTML("beforeend",'<svg class="arrow"><use href="#arr"/></svg>');
   bt.onclick=()=>{if(p.v)pick(p,mode);else {zoom=Math.max(zoom,6);pick(p,'map')}};
   li.append(bt);frag.append(li)
 }
 list.append(frag);list.scrollTop=0
}
function changeZoom(factor,mx=width*.5,my=height*.5){
 if(mode==="pano")fov=clamp(fov/factor,25,94);
 else{
   const z=clamp(zoom*factor,.64,30),s2=scale*z/zoom;
   cx=clamp(cx+(mx-width/2)*(1/scale-1/s2),-896,1280);
   cz=clamp(cz+(my-height/2)*(1/scale-1/s2),-1472,1088);
   zoom=z
 }
 paint();
}
function gestures(canvas){
 let active=null;const touches=new Map();
 let lastGap=null;
 canvas.addEventListener("pointerdown",e=>{
    canvas.setPointerCapture(e.pointerId);
    touches.set(e.pointerId,[e.clientX,e.clientY]);
    active={x:e.clientX,y:e.clientY,drag:false}
 });
 canvas.addEventListener("pointermove",e=>{
    if(!active||!touches.has(e.pointerId))return;
    touches.set(e.pointerId,[e.clientX,e.clientY]);
    if(touches.size===2){
        let [[ax,ay],[bx,by]]=touches.values(),d=Math.hypot(ax-bx,ay-by);
        if(lastGap)changeZoom(d/lastGap);
        lastGap=d;active.drag=true;return
    }
    const dx=e.clientX-active.x,dy=e.clientY-active.y;
    if(Math.abs(dx)+Math.abs(dy)>2)active.drag=true;
    if(mode==="map"){cx=clamp(cx-dx/scale,-896,1280);cz=clamp(cz-dy/scale,-1472,1088)}
    else{angle-=dx*fov/height;tilt=clamp(tilt+dy*fov/height,-84,84)}
    active.x=e.clientX;active.y=e.clientY;paint();
 });
 function release(e){
    if(active&&!active.drag&&mode==="map"&&e.type==="pointerup"){const box=canvas.getBoundingClientRect();chooseMap(e.clientX-box.left,e.clientY-box.top)}
    active=null;touches.delete(e.pointerId);lastGap=null
 }
 canvas.addEventListener("pointerup",release);canvas.addEventListener("pointercancel",release);
 canvas.addEventListener("wheel",e=>{
    e.preventDefault();const b=canvas.getBoundingClientRect();changeZoom(Math.exp(clamp(-e.deltaY*.0016,-.4,.4)),e.clientX-b.left,e.clientY-b.top)
 },{passive:false});
}
for(let tile of [map,globe,fallback])gestures(tile);
for(let name of new Set(scenes.map(p=>p.a)))$("group").add(new Option(name,name));
$("group").onchange=e=>{group=e.target.value;query=$("search").value="";fillList()};
$("search").oninput=e=>{query=e.target.value.trim();fillList()};
$("search").onkeydown=e=>{if(e.key==="Enter")document.querySelector(".row")?.click()};
$("menu").onclick=()=>$("side").classList.toggle("open");$("drawerClose").onclick=()=>$("side").classList.remove("open");
$("copyA").onclick=$("copyB").onclick=copy;
$("center").onclick=()=>mode==="pano"?homePano():homeMap(true);
$("see").onclick=()=>pick(current,"pano");
function switchGroup(isAir){
 query=$("search").value="";group=$("group").value=isAir?"air":"*";fillList();
 const choices=scenes.filter(p=>!!p.air===isAir);
 let target=choices[0];
 if(current.v==="v000"&&isAir)target=choices[0]||target;
 else target=choices.slice().sort((a,b)=>Math.hypot(a.x-current.x,a.z-current.z)-Math.hypot(b.x-current.x,b.z-current.z))[0]||places[0];
 pick(target,"pano")
}
$("sphere").onclick=()=>switchGroup(false);$("fly").onclick=()=>switchGroup(true);
$("plan").onclick=()=>{pick(current,"map");if(zoom>1.5)homeMap()};
$("prev").onclick=()=>step(-1);$("next").onclick=()=>step(1);
$("plus").onclick=()=>changeZoom(1.3);$("minus").onclick=()=>changeZoom(1/1.3);
$("names").onclick=()=>{labelOn=!labelOn;$("names").style.color=labelOn?"":"#baa7b1";paint()};
$("help").onclick=()=>$("dialog").showModal();$("done").onclick=()=>$("dialog").close();
$("expand").onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await scene.requestFullscreen()}catch(e){flash("可按 F11 全屏查看")}};
document.addEventListener("keydown",e=>{
 if(/INPUT|SELECT|TEXTAREA/.test(e.target.tagName)||$("dialog").open)return;
 if(e.key==="ArrowLeft")step(-1);
 if(e.key==="ArrowRight")step(1);
 if(e.key==="Escape")$("side").classList.remove("open")
});
new ResizeObserver(resize).observe(scene);
function start(){
 const code=location.hash.slice(1).split('/');
 const key=code[code.length-1];
 const first=places.find(p=>p.v===key||p.lift===key||p.room===key||p.study===key||(p.b&&"b"+String(p.b).padStart(3,'0')===key))||scenes.find(p=>p.v==="v140");
 if(first.b||first.room||first.lift||first.study){zoom=first.b?7:12;group=$("group").value=first.b?"buildings":first.lift?"lifts":first.study?"study":"rooms";fillList()}
 pick(first,code[0]==="map"||!first.v?"map":"pano")
}
resize();fillList();start();window.addEventListener("hashchange",start);
