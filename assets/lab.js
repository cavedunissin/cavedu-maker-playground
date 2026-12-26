
function v(id){var e=document.getElementById(id);return e?parseFloat(e.value):0}
function sv(id){var e=document.getElementById(id);return e?e.value:""}
function fmt(n,d){if(!isFinite(n))return"—";d=(d===undefined?2:d);return Number(n).toLocaleString("zh-TW",{maximumFractionDigits:d,minimumFractionDigits:0})}
var cv=document.getElementById("cv"),ctx=cv?cv.getContext("2d"):null;
function clear(){ctx.clearRect(0,0,cv.width,cv.height);ctx.fillStyle="#fffdf8";ctx.fillRect(0,0,cv.width,cv.height);ctx.font="15px sans-serif";ctx.fillStyle="#2b2622"}
function line(x1,y1,x2,y2,c,w){ctx.strokeStyle=c||"#2b2622";ctx.lineWidth=w||2;ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke()}
function circ(x,y,r,fill,stroke){ctx.beginPath();ctx.arc(x,y,r,0,7);if(fill){ctx.fillStyle=fill;ctx.fill()}if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=2;ctx.stroke()}}
function txt(s,x,y,c,align,size){ctx.fillStyle=c||"#2b2622";ctx.textAlign=align||"left";ctx.font="bold "+(size||15)+"px sans-serif";ctx.fillText(s,x,y);ctx.textAlign="left"}
function rect(x,y,w,h,fill,stroke){if(fill){ctx.fillStyle=fill;ctx.fillRect(x,y,w,h)}if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=2;ctx.strokeRect(x,y,w,h)}}
function bars(data,maxv,unit){ // data: [[label,value,color],...]
 clear();var W=cv.width,H=cv.height,bw=Math.min(110,(W-120)/data.length-24),base=H-52,top=44;
 line(56,base,W-24,base,"#8a5a33",2);
 data.forEach(function(d,i){var h=Math.max(2,(H-top-52)*Math.min(1,Math.abs(d[1])/(maxv||1)));var x=76+i*((W-120)/data.length);
  rect(x,base-h,bw,h,d[2]||"#c75b26");txt(fmt(d[1],2)+(unit||""),x+bw/2,base-h-8,"#9a4416","center",14);txt(d[0],x+bw/2,base+24,"#2b2622","center",14)});
}
function plot(series,ymin,ymax,ylabel){ // series: [[points,color,label],...] points=[y,...]
 clear();var W=cv.width,H=cv.height,L=64,Rr=W-24,T=34,B=H-44;
 line(L,T,L,B,"#8a5a33",2);line(L,B,Rr,B,"#8a5a33",2);
 txt(fmt(ymax,1),L-8,T+5,"#6f6259","right",13);txt(fmt(ymin,1),L-8,B,"#6f6259","right",13);
 if(ylabel)txt(ylabel,L,T-12,"#6f6259","left",13);
 series.forEach(function(s,si){var pts=s[0];ctx.strokeStyle=s[1];ctx.lineWidth=2.5;ctx.beginPath();
  pts.forEach(function(p,i){var x=L+(Rr-L)*i/(pts.length-1),y=B-(B-T)*(p-ymin)/(ymax-ymin);y=Math.max(T-6,Math.min(B+6,y));i?ctx.lineTo(x,y):ctx.moveTo(x,y)});
  ctx.stroke();if(s[2])txt(s[2],L+8+si*170,T+16,s[1],"left",14)});
}
function metrics(list){document.getElementById("out").innerHTML=list.map(function(m){
 return '<div class="metric"><b>'+m[1]+'</b><span>'+m[0]+'</span></div>'}).join("")}
function verdict(t,cls){var e=document.getElementById("verdict");e.textContent=t;e.className="verdict "+(cls||"")}
function seeded(seed){var s=seed;return function(){s=(s*1103515245+12345)%2147483648;return s/2147483648}}
document.addEventListener("DOMContentLoaded",function(){
 document.querySelectorAll("input[type=range]").forEach(function(e){
  var o=document.getElementById(e.id+"-val");
  function show(){if(o)o.textContent=e.value+(e.dataset.unit||"")}
  e.addEventListener("input",function(){show();if(window.update)update()});show()});
 document.querySelectorAll("select").forEach(function(e){e.addEventListener("change",function(){if(window.update)update()})});
 var cb=document.getElementById("copyprompt");
 if(cb)cb.addEventListener("click",function(){var t=document.getElementById("prompttext").textContent;
  function done(){cb.textContent="已複製 ✓";setTimeout(function(){cb.textContent="複製 Prompt"},1600)}
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,done);
  else{var ta=document.createElement("textarea");ta.value=t;document.body.appendChild(ta);ta.select();try{document.execCommand("copy")}catch(e){}ta.remove();done()}});
 if(window.update)update();
});

/* Per-lab real view counter (GoatCounter public counts; 404 body = 0 views) */
document.addEventListener("DOMContentLoaded",function(){
 var nav=document.querySelector("header.top .wrap"); if(!nav||document.getElementById("labVisits"))return;
 var pill=document.createElement("span"); pill.id="labVisits";
 pill.textContent="👁️ 真實瀏覽 … 次"; pill.title="本頁 GoatCounter 真實瀏覽次數";
 pill.style.cssText="margin-left:auto;padding:.3rem .75rem;border-radius:999px;font-size:.85rem;font-weight:700;white-space:nowrap;background:rgba(255,255,255,.16);color:#fff;border:1px solid rgba(255,255,255,.35)";
 nav.appendChild(pill);
 fetch("https://cavedu.goatcounter.com/counter/"+encodeURIComponent(location.pathname+location.search)+".json")
  .then(function(r){return r.json()})
  .then(function(d){var n=Number(String(d.count||"").replace(/[^0-9]/g,""));
   if(Number.isFinite(n))pill.textContent="👁️ 真實瀏覽 "+n.toLocaleString()+" 次";else pill.style.display="none"})
  .catch(function(){pill.style.display="none"});
});

/* Big easter egg A: first 3D printer (explore 10 labs) */
document.addEventListener("DOMContentLoaded",function(){
 if(location.search.indexOf("embed=1")>=0)return;
 var KEY="cavedu-maker-printer-egg-v1",st={seen:[],unlocked:false};
 try{st=JSON.parse(localStorage.getItem(KEY))||st}catch(e){}
 var slug=location.pathname.split("/").pop().replace(".html","");
 var direct=new URLSearchParams(location.search).get("egg")==="1";
 if(slug&&slug!=="index"&&st.seen.indexOf(slug)<0)st.seen.push(slug);
 var fresh=st.seen.length>=10&&!st.unlocked;
 if(fresh)st.unlocked=true;
 try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}
 if(!st.unlocked&&!direct)return;
 var btn=document.createElement("button");btn.textContent="🖨️ 第一台 3D 列印機";
 btn.style.cssText="position:fixed;right:14px;bottom:14px;z-index:9998;padding:.55rem 1rem;border-radius:999px;border:2px solid #f59e0b;background:#1c1917;color:#fde68a;font-weight:800;cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,.35)";
 btn.onclick=open;document.body.appendChild(btn);
 function open(){
  if(document.getElementById("makerEgg"))return;
  var ov=document.createElement("div");ov.id="makerEgg";
  ov.style.cssText="position:fixed;inset:0;z-index:9999;background:rgba(0,0,0,.72);display:flex;align-items:center;justify-content:center;padding:16px";
  ov.innerHTML='<div style="max-width:520px;width:100%;background:#1c1917;color:#fef3c7;border:3px solid #f59e0b;border-radius:20px;padding:22px;text-align:center;font-family:system-ui">'
  +'<div style="font-size:.85rem;font-weight:800;color:#fbbf24">🏆 探索 10 個實驗室解鎖 · CAVEDU 隱藏大彩蛋</div>'
  +'<h2 style="margin:.5rem 0">🖨️ 第一台 3D 列印機</h2>'
  +'<div style="position:relative;height:230px;background:#292524;border-radius:14px;overflow:hidden">'
  +'<div id="eggHead" style="position:absolute;top:18px;left:10%;width:54px;height:34px;background:#f59e0b;border-radius:8px;transition:left .5s ease-in-out;font-size:20px">🖨️</div>'
  +'<div id="eggDuck" style="position:absolute;bottom:52px;left:50%;transform:translateX(-50%);font-size:84px;clip-path:inset(100% 0 0 0);transition:clip-path 3.2s steps(16),left 1.6s ease-in">🦆</div>'
  +'<div style="position:absolute;bottom:38px;left:8%;right:8%;height:12px;background:#78716c;border-radius:6px"></div>'
  +'<div id="eggLayer" style="position:absolute;bottom:8px;left:0;right:0;font-weight:800;color:#fbbf24">第 1 / 16 層…</div></div>'
  +'<p style="line-height:1.7">Maker 的起點不是買到最厲害的機器，是第一層黏得住、第二層不翹邊，然後你盯著它一層一層把想像印成真的。先動手做，做出來再改——這就是 CAVEDU。</p>'
  +'<button id="eggAgain" style="padding:.55rem 1.1rem;border-radius:999px;border:0;background:#f59e0b;color:#1c1917;font-weight:800;cursor:pointer;margin-right:8px">再印一次</button>'
  +'<button id="eggClose" style="padding:.55rem 1.1rem;border-radius:999px;border:2px solid #f59e0b;background:transparent;color:#fde68a;font-weight:800;cursor:pointer">關閉</button></div>';
  document.body.appendChild(ov);
  function run(){var d=ov.querySelector("#eggDuck"),h=ov.querySelector("#eggHead"),l=ov.querySelector("#eggLayer"),i=0;
   d.style.transition="none";d.style.clipPath="inset(100% 0 0 0)";d.style.left="50%";
   requestAnimationFrame(function(){d.style.transition="clip-path 3.2s steps(16),left 1.6s ease-in";d.style.clipPath="inset(0 0 0 0)"});
   var t=setInterval(function(){i++;h.style.left=(i%2?78:10)+"%";l.textContent=i<16?"第 "+(i+1)+" / 16 層…":"印好了！鴨子下熱床囉 🦆";
    if(i>=16){clearInterval(t);d.style.left="86%"}},200)}
  run();
  ov.querySelector("#eggAgain").onclick=run;
  function close(){ov.remove();document.removeEventListener("keydown",esc)}
  function esc(e){if(e.key==="Escape")close()}
  ov.querySelector("#eggClose").onclick=close;
  ov.addEventListener("click",function(e){if(e.target===ov)close()});
  document.addEventListener("keydown",esc);
 }
 if(fresh||direct)setTimeout(open,direct?300:600);
});

/* Per-lab mischievous easter eggs (assets/fun-eggs-maker.js, daily batches) */
(function(){
 if(!/\/labs\/[^/]+\.html$/.test(location.pathname))return;
 var s=document.createElement("script");
 s.src="../assets/fun-eggs-maker.js?v=2";
 document.head.appendChild(s);
})();
