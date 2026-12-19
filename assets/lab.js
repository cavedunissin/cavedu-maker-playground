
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
