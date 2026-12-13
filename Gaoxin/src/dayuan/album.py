"""Offline review page. Uses only the JPEG files and Scope.png beside it."""
from pathlib import Path
import json
dest=Path(__file__).resolve().parents[2]/'views'/'Dayuan'
# File, place, view, camera elevation in metres, night.
rows=[
 ('Flight','片区','沿天府二街向西',280,0),('All','片区','剑南大道两侧鸟瞰',916,0),('Overhead','片区','正北向正投影',1280,0),
 ('Langshi','朗诗','熙华府 · 天府二街向北',162,0),('LangCorner','朗诗','东南角的竖排楼名',55,0),('LangGarden','朗诗','内庭与架空层上方',242,0),('LangLights','朗诗','街区夜景',211,1),
 ('Shihao','世豪','广场与蓝玻写字楼',114,0),('Mall','世豪','东北角弧屏与入口',46,0),('WestBank','世豪','从如意桥看剑南大道',185,0),
 ('Ito','伊藤','高新店 · 天府二街入口',62,0),('Plaza','伊藤','世豪与伊藤的夜间灯箱',119,1),('Lights','伊藤','商圈夜航',285,1),
 ('Park','大源公园','从东侧看中央公园',377,0),('ParkTop','大源公园','南侧全景与环路',463,0),('ParkEast','大源公园','从东岸看商圈',282,0),
 ('Lake','大源公园','湖岸与弧桥',113,0),('Pier','大源公园','湖心半环木台',34,0),('Ruyi','大源公园','如意桥与双回旋坡道',142,0),('RuyiDusk','大源公园','如意桥夜景',80,1),
 ('Regular','大源公园','源野下沉庭院',104,0),('South','大源公园','天府三街南侧妇儿中心',183,0),
 ('Scope','范围图','建筑细化范围',0,0)]
notes={'朗诗':'17 栋住宅和东北角商业楼分开建模。重点看转角楼名、浅褐色山墙和阳台的节奏。单栋层数按实景和项目资料估算。','世豪':'大屏沿东北角玻璃中庭弯折，剑南大道一侧分组设置广告。采光顶、设备和广告画面为示意。','伊藤':'伊藤高新店单独建模。天府二街一侧保留浅色横向分缝、入口雨棚、红色店名和屋顶鸽形灯箱。','大源公园':'湖面、步道和桥梁依地图线位重建。源野庭院、植被、雕塑和公园南侧妇儿中心按航拍近似还原。','片区':'鹭洲里与鹭洲国际沿用上一版。天府二街北侧是朗诗，南侧是伊藤和世豪，过剑南大道向东是大源中央公园。','范围图':'绿色为本次细化，橙色是上一版保留的鹭洲里与鹭洲国际。蓝灰色校正了周边建筑体量，其余浅灰色仍是基础模型。'}
html="""<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>成都高新 · 大源地景预览</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#193439;background:#f6f6f2;font:15px/1.58 system-ui,"Microsoft YaHei",sans-serif}main{max-width:2030px;width:94%;margin:auto;padding:20px 0 12px}header,.controls,.titlebar,.foot{display:flex;align-items:center;gap:10px}header{justify-content:space-between;margin-bottom:18px}h1,h2,p{margin:0}h1{font-size:26px;letter-spacing:.02em;font-weight:680}small,.meta,.foot{font-size:13px;color:#657773}.eyebrow{letter-spacing:.13em;font-size:12px;color:#08796d;font-weight:650}button,a{font:inherit;color:inherit;cursor:pointer}button{background:transparent;border:none;padding:0}a{text-underline-offset:4px}button:focus-visible,a:focus-visible{outline:3px solid #d89730}nav{display:flex;flex-wrap:wrap;align-items:center;gap:3px}nav button,.controls button,.controls a{padding:7px 15px;border-radius:7px;text-decoration:none}nav button:hover,.controls button:hover,.controls a:hover{background:#e1ebe6}nav [aria-pressed=true],nav [aria-pressed=true]:hover{color:#fff;background:#11665a}.stage{display:grid;grid-template-columns:minmax(0,1fr) minmax(250px,21%);gap:24px;align-items:start}.image{display:block;background:#e9ede9;aspect-ratio:16/9;width:100%;border-radius:6px;overflow:hidden;position:relative;cursor:zoom-in}.image img{width:100%;height:100%;display:block;object-fit:contain}.titlebar{padding:12px 0;justify-content:space-between}h2{font-size:20px;font-weight:650}.controls{gap:4px}.controls button,.controls a{font-size:14px;padding:6px 10px;border:1px solid #c5cfca}.side{display:grid;gap:14px}.map{overflow:hidden;border-radius:5px;border:1px solid #c7d4ce;cursor:zoom-in}.map img{width:100%;display:block}.side p{font-size:14px;line-height:1.85}.line{border-top:1px solid #cdd8d2;padding-top:12px}.count{display:flex;justify-content:space-between;align-items:center;color:#205b51;font-size:14px;font-weight:600}.strip{display:flex;gap:12px;overflow:auto;padding:9px 0 14px;scrollbar-color:#acbfb6 transparent}.strip button{flex:0 0 clamp(138px,12vw,220px);text-align:left;font-size:13px;color:#465955}.strip img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;margin-bottom:6px;border-radius:5px}.strip button[aria-current=true] img{outline:3px solid #137761;outline-offset:-3px}.strip button[aria-current=true]{color:#076655;font-weight:bold}.foot{border-top:1px solid #cad4cc;padding-top:12px;justify-content:space-between}dialog{width:100vw;height:100dvh;max-height:none;max-width:none;border:none;padding:0;background:#101819;color:white}dialog img{width:100%;height:100%;object-fit:contain}dialog button{position:absolute;right:16px;top:14px;background:#101819bc;padding:8px 20px;border-radius:9px}dialog::backdrop{background:#101819}
@media(max-width:1020px){header{align-items:flex-start;flex-direction:column}.stage{display:block}.side{grid-template-columns:30% 1fr;align-items:start}.side .map{grid-row:1/span 3}.side .line{display:none}.foot{flex-wrap:wrap}h2{font-size:16px}nav button{padding:6px 9px}.controls{flex-shrink:0}}
@media(max-width:610px){main{padding-top:12px}.side{grid-template-columns:1fr;gap:4px}.side .map,.controls a{display:none}.side p{font-size:13px}.titlebar{align-items:flex-start}.controls button{font-size:12px}.strip{gap:8px}.meta,.foot{font-size:12px}h1{font-size:22px}nav{font-size:14px}header{margin-bottom:12px}.count{font-size:13px}}
</style></head><body><main>
<header><div><div class="eyebrow">成都高新　/　BLENDER　03</div><h1>大源片区低空预览</h1></div><nav aria-label="按地点查看"></nav></header>
<div class="stage"><section><button class="image" aria-label="放大查看"><img id="view" alt=""></button>
<div class="titlebar"><div><h2></h2><span class="meta"></span></div><div class="controls"><a id="file" target="_blank" rel="noopener">原图 ↗</a><button id="prev" aria-label="上一张">←</button><button id="next" aria-label="下一张">→</button></div></div></section>
<div class="side"><button class="map" aria-label="打开建模范围图"><img src="Scope.png" alt="大源片区建模范围"></button>
<div class="count"><span id="area"></span><span id="pos"></span></div><p id="info"></p>
<p class="line"><small>点击图片放大，左右方向键切换。<br>第 1 帧为日景，第 100 帧为夜景。</small></p>
</div></div>
<div class="strip" aria-label="预览缩略图"></div>
<div class="foot"><span>Blender 实际渲染　·　局部平地，高度与材质近似　·　未在模拟器内采集</span><span>© OpenStreetMap contributors　/　ODbL 1.0</span></div>
</main><dialog><img alt="放大预览"><button>关闭　×</button></dialog>
<script>
const rows=__ROWS__, notes=__NOTES__, $=s=>document.querySelector(s), file=k=>k+(k==='Scope'?'.png':'.jpg');
const nav=$('nav'), strip=$('.strip'), viewer=$('dialog');
let index=0,active='全部',list=[];
function thumb(r,i){
 const b=document.createElement('button'),im=new Image();im.src=file(r[0]);im.alt=r[2];b.append(im,document.createTextNode(r[2]));b.onclick=()=>show(i);strip.append(b)
}
function choose(area,initial){
 active=area;list=rows.filter(r=>area==='全部'?r[0]!=='Scope':r[1]===area);strip.replaceChildren();list.forEach(thumb);
 for(const btn of nav.children)btn.setAttribute('aria-pressed',String(btn.textContent===area));show(Math.max(0,list.findIndex(r=>r[0]===initial)));
}
function show(n){
 index=(n+list.length)%list.length;const [k,a,t,z,night]=list[index];const im=$('#view');
 im.src=file(k);im.alt=t;$('h2').textContent=t;$('.meta').textContent=z?('机位高约 '+z+' m　·　'+(night?'夜景':'日景')+'　·　2240 × 1260'):'模型分区示意　·　正北向';$('#file').href=file(k);
 $('#area').textContent=a;$('#pos').textContent=(index+1)+' / '+list.length;$('#info').textContent=notes[a];$('dialog img').src=file(k);$('dialog img').alt=t;
 Array.from(strip.children).forEach((c,j)=>c.setAttribute('aria-current',String(j===index)));
 const btn=strip.children[index];strip.scrollLeft=btn.offsetLeft-strip.offsetLeft-(strip.clientWidth-btn.offsetWidth)/2;
 $('.controls').querySelectorAll('button').forEach(b=>b.hidden=list.length===1)
}
for(const a of ['全部','朗诗','世豪','伊藤','大源公园','片区','范围图']){const b=document.createElement('button');b.textContent=a;b.onclick=()=>choose(a);nav.append(b)}
$('#prev').onclick=()=>show(index-1);$('#next').onclick=()=>show(index+1);$('.image').onclick=()=>viewer.showModal();
$('.map').onclick=()=>{if(active==='范围图')viewer.showModal();else choose('范围图')};viewer.onclick=()=>viewer.close();
document.onkeydown=e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();show(index+(e.key==='ArrowLeft'?-1:1))}};
const target=decodeURIComponent(location.hash.slice(1));choose(target==='Scope'?'范围图':'全部',target);
</script></body></html>"""
(dest/'index.html').write_text(html.replace('__ROWS__',json.dumps(rows,ensure_ascii=False)).replace('__NOTES__',json.dumps(notes,ensure_ascii=False)),'utf-8')
