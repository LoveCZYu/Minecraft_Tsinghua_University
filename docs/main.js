'use strict';
const $=id=>document.getElementById(id);
const all=s=>Array.from(document.querySelectorAll(s));
const here='https://github.com/LoveCZYu/Minecraft_Tsinghua_University/releases/latest/download/';
for(const e of all('[data-file]')){
 const n=e.dataset.file,local=n.endsWith('.jar')||n.startsWith('Tsinghua-University-Java-')||n.startsWith('Tsinghua-University-Furniture-');
 e.href=local?(location.protocol==='file:'?'https://loveczyu.github.io/Minecraft_Tsinghua_University/download/':'download/')+n:here+n;
 if(local)e.download=n;
}
const translations=all('[data-en]').map(n=>[n,n.textContent,n.dataset.en]);
let english=false,timer;
try{english=localStorage.getItem('campus-lang')==='en'}catch{}
if(new URLSearchParams(location.search).get('lang')==='en')english=true;
const tr=(cn,en)=>english?en:cn;
const hero=[['gate','二校门','Old Gate'],['dome','大礼堂','Auditorium'],['school','清华学堂','Tsinghua Xuetang'],['sunset','近春园','Lotus Pond']];
const loop=$('loop'),film=$('movie'),dialog=$('cinema'),reduce=matchMedia('(prefers-reduced-motion:reduce)');
let heroIndex=0,rolling=!reduce.matches,viewing=true;
const text=(el,txt)=>{el.textContent=txt};
const iconArrow='<svg aria-hidden="true"><use href="#arrow"/></svg>';
const pad=n=>String(n).padStart(2,'0');
const mask=(elm,k)=>{Array.from(elm.children).forEach((n,i)=>{n.classList.toggle('active',i===k);n.setAttribute('aria-pressed',String(i===k))})};
const spotData=[
 ['二校门','Old Gate',0,0,'v140','gate','home','从清华路穿过三座拱门。向北找日晷，再沿草坪望向大礼堂。','Start on Tsinghua Road. Follow the central arch north to the sundial and the lawn.'],
 ['大礼堂','Auditorium',13,-303,'v142','dome','tp @s 13.5 64 -246.5 180 -14','穿过四根门廊立柱，在红砖墙内看座席、舞台和穹顶。','Walk between the four columns, then step inside to see the stage and seating beneath the dome.'],
 ['水木清华','Shuimu Qinghua',-111,-246,'v151','pond','tp @s -109.5 64 -286.5 0 -7','从北岸看水木清华的匾额，沿水边向西去近春园。','Look across the water at the inscription on the garden hall. Head west along the shore to Jinchun Garden.'],
 ['图书馆','Library',-15,-529,'v010','library','west','从内院进入逸夫馆，往北穿过连廊去李文正馆。楼层图里可切换首层、阅览层和下沉书店。','Enter Yifu Library through the courtyard, then take the passage north to Mochtar Riady Library. The guide also shows the lower bookshop.'],
 ['求真书院','Qiuzhen College',-658,-320,'v000','qz','qz','正门外是至真大道。走楼梯 A 下到 G 层，继续寻找厚德斋、LG 教学区和 132 个房号。','Start at Shuimo. Take staircase A to the G level and explore Houde Hall, the LG teaching wing and the directory of 132 rooms.'],
 ['澜园','Lanyuan',46,278,'v031','lan','lan','在照澜院找到社区购物中心。穿过一层的生鲜市场，上楼便是澜园的用餐区。','Find the community shopping centre in Zhaolanyuan. The two dining levels are above the ground-floor market.'],
 ['北体育馆','North Gym',742,-706,'v091','rink','rink','从南侧广场进馆，沿楼梯或乘电梯下到冰场。二层有三片网球场。','From the south plaza, take the stairs or lift down to the ice rink. Three tennis courts sit on the upper level.'],
 ['陈明游泳馆','Aquatics',596,-674,'v235','gym','tp @s 597.5 64 -653.5 180 -12','抬头看门楣上的蓝色馆名，再进去看泳道、跳水台和长跨屋顶。','Look up at the blue name above the door and follow the pool lanes towards the diving platforms.'],
 ['主楼','Main Building',694,-69,'v170','main','tp @s 694.5 64 64.5 180 -10','沿校园东侧的中轴走向主楼，在台阶上回望东南门。','Approach the Main Building along the eastern axis and look back down the steps towards the Southeast Gate.'],
 ['紫荆公寓','Zijing Residences',487,-1241,'a030','residences','tp @s 474.5 64 -1101.5 90 1','从 W 楼的折线屋顶往南看。街道、食堂和宿舍之间分布着自行车棚。','Look south over the zigzag façades of the W-shaped residences, then visit the dining halls and bicycle shelters.']
];
const chapters=[
 ['逸夫馆的内院门','Through the library courtyard','mc-west','北馆和西馆在一至三层有连接。站在内院门前，沿图中的紫线可以走到北馆连接厅。','The West and North sections connect on three floors. Follow the marked ground-floor route from the courtyard to the north lobby.','tour/routes.html#lib','从西馆走到北馆','Follow the route','逸夫馆','Yifu Library'],
 ['水磨的房号','Rooms at Shuimo','study','把指路图上的房号和楼梯对应到存档。搜索 G347 或 LG044 可以看到所在楼层、门口坐标和转弯点。','Find G347 or LG044. Each entry identifies the floor, the door and a route from the entrance, including changes of level.','tour/routes.html#qz/G347','查水磨楼层','Find a room','求真讲堂','Qiuzhen Lecture Hall'],
 ['电梯里的楼层面板','Ride the lifts','mc-panel','选装 Fabric 模组后，走入轿厢、按下层号，门会随行程关闭和开启。目录说明哪些电梯有资料支持，哪些为游览补设。','The optional Fabric mod adds a working control panel, cabin motion, doors and arrival chimes. The directory distinguishes documented and inferred lift positions.','tour/lifts.html#yifu','查看电梯目录','Lift directory','逸夫馆电梯','Yifu Library lift'],
 ['冰场与看台','Below the courts','mc-ice','穿过北体育馆的入口大厅，下到 B2 层。冰面、球门、护板和看台都在玻璃后面。','Enter the North Gym and head to B2. The ice, goals, boards and stands lie behind the rink glass.','tour/routes.html#gym','找到冰场','Find the rink','北体育馆','North Gym']
];
const examples=[[230,'逸夫馆','Yifu Library'],[231,'李文正馆','North Library'],[194,'北体育馆','North Gym'],[213,'至正楼','Zhizheng Hall'],[542,'澜园','Lanyuan'],[367,'主楼','Main Building'],[326,'工字厅','H-shaped Hall']];
let spot=0,chapter=0,sample=0;
function button(node,title,callback){
 const b=document.createElement('button');b.type='button';b.textContent=title;b.addEventListener('click',callback);node.append(b);return b
}
function renderControl(){
 const entry=hero[heroIndex];text($('heroLocation'),tr(entry[1],entry[2]));
 all('.scrub button').forEach((b,i)=>{b.classList.toggle('on',i===heroIndex);b.setAttribute('aria-label',tr(hero[i][1],hero[i][2]));b.setAttribute('aria-pressed',String(i===heroIndex))});
 text($('pause'),rolling?'Ⅱ':'▶');$('pause').setAttribute('aria-label',rolling?tr('暂停','Pause'):tr('播放','Play'));
 $('pause').setAttribute('aria-pressed',String(!rolling))
}
function sync(){
 if(rolling&&!document.hidden&&viewing&&!dialog.open)loop.play().catch(e=>{if(e.name==='NotAllowedError'){rolling=false;renderControl()}});
 else loop.pause()
}
function setHero(i){
 heroIndex=i;let id=hero[i][0];loop.poster='media/'+id+'.webp';loop.src='media/'+id+'.mp4';loop.muted=true;
 all('.scrub button').forEach((b,j)=>b.style.setProperty('--p',j===i&&!rolling?1:0));renderControl();sync()
}
hero.forEach((v,i)=>button(document.querySelector('.scrub'),'',()=>setHero(i)));
loop.onended=()=>setHero((heroIndex+1)%hero.length);
loop.ontimeupdate=()=>{if(loop.duration)all('.scrub button')[heroIndex].style.setProperty('--p',loop.currentTime/loop.duration)};
$('pause').onclick=()=>{rolling=!rolling;renderControl();sync()};
document.addEventListener('visibilitychange',sync);
if('IntersectionObserver'in window)new IntersectionObserver(([e])=>{viewing=e.isIntersecting;sync()}).observe(document.querySelector('.hero'));
function openFilm(){
 loop.pause();dialog.showModal();document.documentElement.style.overflow='hidden';film.play().catch(()=>{});
 $('top').classList.remove('open');$('navButton').setAttribute('aria-expanded','false')
}
for(let b of all('[data-film]'))b.onclick=openFilm;
$('closeFilm').onclick=()=>dialog.close();
dialog.onclick=e=>{if(e.target===dialog)dialog.close()};
dialog.onclose=()=>{film.pause();document.documentElement.style.overflow='';sync()};
$('navButton').onclick=()=>{const open=$('top').classList.toggle('open');$('navButton').setAttribute('aria-expanded',String(open))};
for(let a of all('nav a'))a.onclick=()=>{$('top').classList.remove('open');$('navButton').setAttribute('aria-expanded','false')};
function choose(i){
 spot=i;const [cn,en,x,z,v,pic,cmd,desc,translation]=spotData[i];
 mask($('places'),i);mask($('pins'),i);
 text($('spotTitle'),tr(cn,en));text($('spotEn'),tr(en,cn));text($('spotCount'),pad(i+1)+' / '+pad(spotData.length));
 $('spotImage').src='media/'+pic+'.webp';$('spotImage').alt=tr(cn,en);
 $('spotLink').href=$('spotEnter').href='tour/campus.html#'+v;
 text($('spotDesc'),tr(desc,translation))
}
function locate(){
 $('places').replaceChildren();$('pins').replaceChildren();
 spotData.forEach(([cn,en,x,z],i)=>{
   let title=tr(cn,en);const s=button($('places'),title,()=>choose(i));
   const b=button($('pins'),String(i+1),()=>choose(i));b.title=title;b.setAttribute('aria-label',title);
   let dx=i===2?-11:i===6?7:i===7?-4:0;
   b.style.setProperty('--x','calc('+((x+896)*100/2176)+'% + '+dx+'px)');b.style.setProperty('--z',(z+1472)*100/2560+'%')
 });
 choose(spot)
}
async function copyValue(s){
 try{await navigator.clipboard.writeText(s)}catch{
   const node=document.createElement('textarea');node.value=s;node.style='position:fixed;left:-10000px';document.body.append(node);node.select();
   let ok=false;try{ok=document.execCommand('copy')}catch{}node.remove();if(!ok){prompt(tr('复制传送命令','Copy this command'),s);return}
 }
 text($('snack'),tr('已复制，回到游戏按 T 粘贴','Copied. Press T in the game and paste.'));$('snack').hidden=false;clearTimeout(timer);timer=setTimeout(()=>$('snack').hidden=true,2800)
}
$('spotCopy').onclick=()=>{const cmd=spotData[spot][6];copyValue(cmd.startsWith('tp ')?'/'+cmd:'/function qinghua:'+cmd)};
function openCh(i){
 chapter=i;
 all('.chapter').forEach((c,j)=>{c.classList.toggle('active',j===i);c.firstElementChild.setAttribute('aria-expanded',String(j===i))});
 const a=chapters[i];$('detailPhoto').src='media/'+a[2]+'.webp';$('detailPhoto').alt=tr(a[8],a[9]);
 text($('detailLabel'),a[8]+'　/　'+a[9])
}
function explain(){
 $('chapters').replaceChildren();
 chapters.forEach((a,i)=>{
    const item=document.createElement('div');item.className='chapter';button(item,tr(a[0],a[1]),()=>openCh(i));
    const inner=document.createElement('div'),p=document.createElement('p'),l=document.createElement('a');
    p.textContent=tr(a[3],a[4]);l.href=a[5];l.textContent=tr(a[6],a[7]);l.insertAdjacentHTML("beforeend",iconArrow);
    inner.append(p,l);item.append(inner);$('chapters').append(item)
 });
 openCh(chapter)
}
function split(){
 const r=$('range').value/100,outline=OUTLINES[examples[sample][0]],[w,h]=outline.view;
 const bw=$('plan').clientWidth,bh=$('plan').clientHeight,available=$('overlay').clientWidth;
 const unit=Math.min(bw/w,bh/h),clipAt=Math.max(0,Math.min(w,(available*r-(available-unit*w)/2)/unit));
 $('clipping').setAttribute('width',clipAt);
 $('divider').style.left=(r*100)+'%'
}
function shape(i){
 sample=i;mask($('which'),i);
 const [id,cn,en]=examples[i],o=OUTLINES[id];
 $('plan').setAttribute('viewBox','0 0 '+o.view.join(' '));$('ref').setAttribute('d',o.refpath);$('vox').setAttribute('d',o.structure);
 $('clipping').setAttribute('height',o.view[1]);$('wipe').setAttribute('width',o.view[0]);$('wipe').setAttribute('height',o.view[1]);
 text($('iou'),o.iou+'%');text($('shift'),o.gap.toFixed(2)+' m');$('seeRecord').href='tour/catalog.html#b'+id;text($('seeRecord'),tr(cn,en)+' ↗');
 split()
}
const lectureSet=[["j362_6a001", "6A001", "六教 A 区 · 6A001", "Building 6 · 6A001", "走下零层，橙白两色的座椅各带一块写字板。试着从后排看向前方的屏幕，再到窗边拉开蓝色布帘。", "On level 0, orange and white chairs have individual writing tablets. Look towards the screen, then go to the window and draw back the blue curtains.", "tour/routes.html#t362/6A001", "https://vr.tsinghua.edu.cn/xnsy/1744600312867902/index.html#node97"], ["j358_6c101", "6C101", "六教 C 区 · 6C101", "Building 6 · 6C101", "蓝色软座朝向整面绿板。后排抬高了一格，沿中间过道走到前排，可以换个角度看讲台。", "Rows of blue upholstered chairs face a green board. The rear seats are raised by one block. Walk down the centre aisle for a closer view of the lectern.", "tour/routes.html#t358/6C101", "https://vr.tsinghua.edu.cn/xnsy/1758168651429905/index.html#node104"], ["j235_407", "407", "新水利馆 · 407", "New Hydraulic Engineering Hall · 407", "穿过木色墙面之间的过道，红色座位向讲台一排排展开。这间报告厅和同楼的普通教室用的是两套家具。", "Red seats line the aisles of this wood-panelled lecture hall. The furniture differs from the blue chairs and pale desks in the smaller rooms downstairs.", "tour/routes.html#t235/407", "https://vr.tsinghua.edu.cn/xnsy/1756732617647349/index.html#node65"], ["j268_5313", "5313", "自强科技楼 · 5313", "Ziqiang Building 5 · 5313", "教室里布置了电脑、投影设备和分格绿板。出门可以去三层中庭看紫色飘带。房间在楼层内的位置按游戏空间估排。", "Find the computer desks, projector and sliding boards. Outside, a purple ribbon hangs above the third-floor atrium. This room’s position on the floor is approximate.", "tour/routes.html#t268/5313", "https://vr.tsinghua.edu.cn/xnsy/1756965240310738/index.html#node25"], ["j354_3102", "3102", "三教三段 · 3102", "Building 3, Section 3 · 3102", "深色座椅配浅色写字板，迎面是一块大屏。再往楼上走，教室里的墙面会从蓝色换成紫色、绿色。", "Dark seats and writing tablets face a large screen. The accent walls change from blue to purple and green as you move up the building.", "tour/routes.html#t354/3102", "https://vr.tsinghua.edu.cn/xnsy/1757053578226922/index.html#node7"], ["j570_b107", "B107", "法律图书馆 · B107", "Law Library · B107", "到地下一层，试试带写字板的蓝绿色座椅。隔壁区域还可以找到木质阶梯座席和白色投影幕。", "Downstairs, blue-green seats have individual writing tablets. Other rooms on this level have tiered wooden desks facing white projection screens.", "tour/routes.html#t570/B107", "https://vr.tsinghua.edu.cn/xnsy/1756729963959210/index.html#node7"]];
let roomIndex=0, seated=false;
function chooseRoom(index,change=false){
 if(change)seated=false;
 roomIndex=index;
 const [key,no,cn,en,desc,eng,route,vr]=lectureSet[index];
 mask($('sampleList'),index);
 text($('courseNumber'),pad(index+1)+'   /   06');
 text($('roomName'),tr(cn,en));text($('lookFor'),tr(desc,eng));
 $('goRoom').href=route;$('goVR').href=vr;
 $('lecture').src='media/seat-'+key+(seated?'-sit':'')+'.webp';$('lecture').alt=tr(cn,en);
 text($('copyRoom').querySelector('span'),seated?tr('复制椅旁传送 · 家具版','Copy seat command · Furniture'):tr('复制教室传送命令','Copy classroom command'));
 text($('pose'),seated?tr('看教室全貌','Room view'):tr('坐下来看看','View from a seat'));
 $('pose').setAttribute('aria-pressed',String(seated));
 $('copyRoom').onclick=()=>copyValue('/function qinghua:'+(seated?'seat/':'study/')+key)
}
for(const [i,[key,no,cn,en]]of lectureSet.entries()){
 const b=button($('sampleList'),no,()=>chooseRoom(i,true)),im=new Image();im.loading='lazy';im.src='media/seat-'+key+'-thumb.webp';im.alt='';b.prepend(im);b.title=cn+' / '+en
}
$('pose').onclick=()=>{seated=!seated;chooseRoom(roomIndex)};

function translate(){
 chooseRoom(roomIndex);
 document.documentElement.lang=english?'en':'zh-CN';text($('lang'),english?'中文':'EN');$('lang').setAttribute('aria-label',tr('Switch to English','切换中文'));
 for(let [n,z,e] of translations)n.textContent=tr(z,e);
 locate();explain();renderControl();$('which').replaceChildren();
 examples.forEach(([id,cn,en],i)=>button($('which'),tr(cn,en),()=>shape(i)));shape(sample);
}
$('range').oninput=split;window.addEventListener('resize',split);
$('lang').onclick=()=>{english=!english;try{localStorage.setItem('campus-lang',english?'en':'zh')}catch{}translate()};
translate();setHero(0);
if(location.hash==='#film')openFilm();
