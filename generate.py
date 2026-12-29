#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CAVEDU Maker Playground 產生器：資料驅動，產出 index / labs/*.html / projects.html / projects/*.html / assets / README。
重跑：python3 generate.py（產出一致，無外部相依）"""
import json, os, html
ROOT = os.path.dirname(os.path.abspath(__file__))

CATS = [
 ("mech","機構與運動","#b94a1c"),
 ("circuit","電路與電子","#8c5e04"),
 ("control","感測與控制","#2d6a49"),
 ("make","設計與製造","#6b3d7d"),
 ("product","產品與使用者","#245b78"),
 ("project","專題整合與永續","#7a4d28"),
]
CATNAME = {c[0]:c[1] for c in CATS}
CATCOLOR = {c[0]:c[2] for c in CATS}

def R(i,label,mn,mx,step,val,unit=""): return dict(kind="range",id=i,label=label,min=mn,max=mx,step=step,val=val,unit=unit)
def S(i,label,opts,val=None): return dict(kind="select",id=i,label=label,opts=opts,val=val if val is not None else opts[0][0])
def B(i,label): return dict(kind="button",id=i,label=label)

LABS=[]
def lab(**kw): LABS.append(kw)

CSS = r"""
:root{
 --bg:#f6ecd8;--ink:#23170e;--muted:#63554b;--accent:#c2410c;--accent2:#c2410c;--accent-dark:#9a3412;
 --amber:#f59e0b;--wood:#7c512d;--card:#fffdf9;--line:#e0cba8;--kraft:#efe0c3;--shadow:rgba(68,38,14,.12)
}
*{box-sizing:border-box}
body{
 margin:0;font-family:"Noto Sans TC","PingFang TC","Microsoft JhengHei",system-ui,sans-serif;
 background:var(--bg);
 background-image:
  radial-gradient(rgba(124,81,45,.07) 1px,transparent 1px),
  repeating-linear-gradient(0deg,transparent,transparent 27px,rgba(124,81,45,.045) 28px);
 background-size:28px 28px,100% 28px;
 color:var(--ink);line-height:1.65;-webkit-font-smoothing:antialiased
}
a{color:var(--accent-dark);text-underline-offset:3px}
:focus-visible{outline:3px solid var(--amber);outline-offset:2px;border-radius:4px}
.skip-link{position:absolute;left:-9999px;top:0;background:#23170e;color:#fff;padding:10px 16px;font-weight:800;z-index:100;border-radius:0 0 8px 0}
.skip-link:focus{left:12px;top:0}
header.top{background:#23170e;color:#f5ead9;padding:12px 20px;border-bottom:4px solid var(--accent);box-shadow:0 4px 14px rgba(35,23,14,.18)}
header.top .wrap{max-width:1140px;margin:auto;display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;justify-content:space-between}
header.top nav{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center}
header.top a{color:#f3d5b5;text-decoration:none;font-size:.9rem;font-weight:600;padding:4px 8px;border-radius:6px;transition:background .15s,color .15s}
header.top nav a:hover{background:rgba(255,255,255,.1);color:#fff;text-decoration:none}
.brand{font-weight:900;letter-spacing:.03em;color:#fff!important;font-size:1.08rem;padding:4px 0!important;display:inline-flex;align-items:center;gap:8px}
.brand-dot{width:10px;height:10px;border-radius:3px;background:var(--amber);display:inline-block;transform:rotate(45deg)}
main{max-width:1140px;margin:auto;padding:22px 16px 64px}
.crumb{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;margin:0 0 12px;font-size:.93rem;font-weight:700}
h1{font-size:clamp(1.75rem,4.5vw,2.75rem);line-height:1.2;margin:.15em 0 .28em;letter-spacing:-.01em}
h2{font-size:1.28rem;border-left:6px solid var(--accent);padding-left:11px;margin:1.35em 0 .6em;letter-spacing:-.005em}
.lede{color:var(--muted);max-width:46em}
.tag{display:inline-block;padding:3px 12px;border-radius:999px;color:#fff;font-size:.8rem;font-weight:800;letter-spacing:.03em}
.hero{
 background:linear-gradient(135deg,#c2410c 0%,#9a3412 58%,#6c240c 100%);
 color:#fff;border-radius:20px;padding:28px 28px 24px;
 box-shadow:0 14px 32px rgba(108,36,12,.28),inset 0 1px 0 rgba(255,255,255,.2);
 position:relative;overflow:hidden;border:1px solid rgba(255,255,255,.15)
}
.hero:before{
 content:"";position:absolute;inset:0;pointer-events:none;
 background-image:linear-gradient(rgba(255,255,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.06) 1px,transparent 1px);
 background-size:24px 24px
}
.hero:after{content:"";position:absolute;right:-46px;top:-46px;width:230px;height:230px;border:24px solid rgba(255,255,255,.12);border-radius:50%;pointer-events:none}
.hero h1{color:#fff;max-width:15em;position:relative;z-index:1;text-shadow:0 2px 10px rgba(0,0,0,.15)}
.hero .one{font-size:1.08rem;font-weight:600;margin:.2em 0 18px;color:#fff7ed;position:relative;z-index:1;max-width:40em}
.hero .kicker{display:inline-block;font-weight:900;letter-spacing:.16em;font-size:.78rem;color:#fef3c7;background:rgba(35,23,14,.34);padding:3px 10px;border-radius:999px;border:1px solid rgba(255,255,255,.18);position:relative;z-index:1;text-transform:uppercase}
.bignums{display:flex;gap:12px;flex-wrap:wrap;position:relative;z-index:1}
.bignum{
 background:rgba(35,23,14,.32);backdrop-filter:blur(4px);
 border:1.5px solid rgba(255,255,255,.32);border-radius:14px;padding:12px 20px;min-width:156px
}
.bignum b{font-size:2.6rem;line-height:1;display:block;font-variant-numeric:tabular-nums;color:#fff}
.bignum span{font-weight:800;font-size:.95rem;color:#fff7ed;display:block;margin-top:4px}
.bignum small{display:block;color:#fff7ed;font-size:.8rem;margin-top:2px;font-weight:600}
.wallentry{
 display:flex;gap:18px;align-items:center;flex-wrap:wrap;
 background:linear-gradient(120deg,#23170e 0%,#362417 100%);
 color:#fff;text-decoration:none;border-radius:18px;padding:20px 24px;margin:18px 0 8px;
 border:2px solid var(--amber);box-shadow:0 10px 24px rgba(35,23,14,.16);
 transition:transform .16s ease,box-shadow .16s ease
}
.wallentry:hover{transform:translateY(-2px);box-shadow:0 14px 28px rgba(35,23,14,.24)}
.wallentry .big{
 font-size:2.3rem;font-weight:900;color:var(--amber);line-height:1;
 background:rgba(245,158,11,.12);border:1.5px solid rgba(245,158,11,.4);
 padding:10px 16px;border-radius:14px;font-variant-numeric:tabular-nums
}
.wallentry h2{border:0;padding:0;margin:0;color:#fff;font-size:1.45rem}
.wallentry p{margin:.2em 0 0;color:#f3d5b5;font-size:.95rem}
.wallentry .go{
 margin-left:auto;background:linear-gradient(180deg,#c2410c 0%,#a63609 100%);color:#fff;font-weight:800;
 padding:10px 20px;border-radius:999px;font-size:.95rem;border:1px solid rgba(255,255,255,.22);
 box-shadow:inset 0 1px 0 rgba(255,255,255,.18);white-space:nowrap
}
.section-head{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 16px;margin:1.3em 0 .6em}
.section-head h2{margin:0}
.count-pill{
 display:inline-flex;align-items:baseline;gap:6px;white-space:nowrap;
 background:#fbf5ea;border:1.5px solid var(--line);border-radius:999px;
 padding:6px 14px;font-size:.88rem;color:var(--muted);font-weight:700
}
.count-pill b{color:var(--accent-dark);font-size:1.1rem;font-variant-numeric:tabular-nums}
.toolbar{
 background:var(--card);border:1.5px solid var(--line);border-radius:16px;
 padding:12px 16px;margin:10px 0 18px;box-shadow:0 4px 12px var(--shadow);
 display:flex;flex-direction:column;gap:10px
}
.filters{display:flex;flex-wrap:wrap;gap:7px;margin:0}
.filters button{
 border:1.5px solid var(--line);background:#fbf5ea;color:var(--ink);
 padding:6px 14px;border-radius:999px;cursor:pointer;font:inherit;font-size:.88rem;font-weight:700;
 transition:background .14s,border-color .14s,color .14s,transform .1s
}
.filters button:hover{border-color:var(--wood);background:var(--kraft)}
.filters button.on{background:linear-gradient(180deg,#c2410c 0%,#a63609 100%);border-color:#9a3412;color:#fff;box-shadow:0 2px 8px rgba(194,65,12,.25),inset 0 1px 0 rgba(255,255,255,.18)}
.search-row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between}
.search-wrap{position:relative;flex:1;min-width:220px;max-width:440px}
.search-wrap svg{position:absolute;left:12px;top:50%;transform:translateY(-50%);width:17px;height:17px;color:var(--muted);pointer-events:none}
#search,#psearch{
 width:100%;padding:10px 14px 10px 38px;border:1.5px solid var(--line);border-radius:11px;
 font:inherit;font-size:.95rem;background:#fff;color:var(--ink);transition:border-color .15s,box-shadow .15s
}
#search:focus,#psearch:focus{outline:none;border-color:var(--accent);box-shadow:0 0 0 3px rgba(194,65,12,.15)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(252px,1fr));gap:16px;margin-top:4px}
.card{
 background:var(--card);border:1.5px solid var(--line);border-radius:16px;overflow:hidden;
 text-decoration:none;color:var(--ink);display:flex;flex-direction:column;height:100%;
 box-shadow:0 3px 10px var(--shadow);
 transition:transform .16s ease,box-shadow .16s ease,border-color .16s ease
}
.card:hover{transform:translateY(-4px);box-shadow:0 14px 28px rgba(68,38,14,.18);border-color:var(--wood)}
.cardhead{
 height:98px;display:flex;align-items:center;justify-content:center;color:#fff;
 position:relative;overflow:hidden;padding:10px;
 background-image:radial-gradient(circle at 50% 52%,rgba(255,255,255,.16) 0%,rgba(0,0,0,.22) 100%);
 box-shadow:inset 0 1px 0 rgba(255,255,255,.22),inset 0 -1px 0 rgba(0,0,0,.2)
}
.cardhead:before{
 content:"";position:absolute;inset:0;pointer-events:none;
 background-image:linear-gradient(rgba(255,255,255,.09) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.09) 1px,transparent 1px);
 background-size:16px 16px
}
.cardhead:after{
 content:"";position:absolute;width:82px;height:82px;border-radius:50%;
 border:1.5px dashed rgba(255,255,255,.24);pointer-events:none
}
.cardhead svg{width:52px;height:52px;position:relative;z-index:1;filter:drop-shadow(0 2px 4px rgba(0,0,0,.18))}
.card-idx{
 position:absolute;top:8px;left:10px;z-index:1;
 font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
 font-size:.72rem;font-weight:800;letter-spacing:.06em;
 background:rgba(0,0,0,.28);color:#fff;padding:2px 7px;border-radius:6px
}
.card-meta-top{
 position:absolute;top:8px;right:10px;z-index:1;
 font-size:.72rem;font-weight:700;
 background:rgba(255,255,255,.2);color:#fff;padding:2px 8px;border-radius:999px
}
.cardbody{padding:14px 16px 15px;display:flex;flex-direction:column;flex:1}
.card h3{margin:.05em 0 .35em;font-size:1.1rem;line-height:1.35;color:var(--ink)}
.card p{margin:0 0 12px;color:var(--muted);font-size:.9rem;line-height:1.52}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto}
.chip{background:var(--kraft);border:1px solid var(--line);border-radius:999px;padding:2px 10px;font-size:.78rem;font-weight:700;color:#5c3a1e}
.empty-box{
 background:var(--card);border:2px dashed var(--line);border-radius:16px;
 padding:28px 20px;text-align:center;margin-top:16px;color:var(--muted)
}
.empty-box p{margin:0 0 12px;font-weight:700;font-size:1rem}
.empty-box button{
 background:linear-gradient(180deg,#c2410c 0%,#a63609 100%);color:#fff;border:1px solid rgba(255,255,255,.18);border-radius:999px;
 padding:8px 18px;font:inherit;font-weight:800;cursor:pointer;box-shadow:inset 0 1px 0 rgba(255,255,255,.18)
}
.panel{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:20px;margin:16px 0;box-shadow:0 4px 14px var(--shadow)}
.playpanel{border:2.5px solid var(--accent);box-shadow:0 12px 28px rgba(194,65,12,.14)}
.labhero{
 border-radius:18px;color:#fff;padding:24px 26px;margin:10px 0 16px;
 position:relative;overflow:hidden;box-shadow:0 10px 24px rgba(35,23,14,.18)
}
.labhero:before{
 content:"";position:absolute;inset:0;pointer-events:none;
 background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);
 background-size:20px 20px
}
.labhero>*{position:relative;z-index:1}
.labhero h1{color:#fff;margin:.3em 0 .25em}
.labhero p{margin:.2em 0 .75em;font-weight:600;color:#fff7ed}
.labhero .chip{background:#fff7ed;border-color:rgba(255,255,255,.6);color:var(--ink)}
.controls{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px 22px}
.ctl label{display:flex;justify-content:space-between;font-weight:800;font-size:.94rem;margin-bottom:4px}
.ctl label output{color:var(--accent-dark);font-variant-numeric:tabular-nums}
.ctl input[type=range]{width:100%;accent-color:var(--accent);height:30px;cursor:pointer}
.ctl select{width:100%;padding:9px 11px;border:1.5px solid var(--line);border-radius:10px;font:inherit;background:#fff;color:var(--ink)}
.ctl button,.copybtn{
 background:linear-gradient(180deg,#c2410c 0%,#a63609 100%);color:#fff;border:1px solid rgba(255,255,255,.18);padding:10px 20px;border-radius:10px;
 font:inherit;font-weight:800;cursor:pointer;transition:background .15s,transform .1s;
 box-shadow:inset 0 1px 0 rgba(255,255,255,.18)
}
.ctl button:hover,.copybtn:hover{background:var(--accent-dark)}
.ctl button:active,.copybtn:active{transform:scale(.98)}
canvas{width:100%;height:auto;background:#fffdf9;border:1.5px solid var(--line);border-radius:14px;margin-top:14px}
.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(155px,1fr));gap:10px;margin-top:14px}
.metric{background:#fdefd8;border:1.5px solid #ecc68c;border-radius:14px;padding:12px 15px}
.metric b{display:block;font-size:1.6rem;line-height:1.15;color:var(--accent-dark);font-variant-numeric:tabular-nums}
.metric span{font-size:.84rem;color:var(--muted);font-weight:700}
.verdict{margin-top:12px;padding:13px 17px;border-radius:12px;font-weight:800;background:#e6f2e8;border-left:6px solid #2d6a49;color:#1b4332}
.verdict.warn{background:#fdf0d5;border-color:#a16207;color:#5c3a04}
.verdict.bad{background:#fbe3dd;border-color:#b91c1c;color:#7f1d1d}
.mis{background:#23170e;color:#f5ead9;border-radius:14px;padding:14px 18px;margin:12px 0;border-left:5px solid var(--amber)}
.mis b{color:#fbbf24}
.takeaway{
 background:#fff8eb;border:1.5px solid #e6c690;border-left:6px solid var(--accent);
 border-radius:14px;padding:14px 18px;margin:16px 0;font-weight:800;color:var(--ink)
}
pre.prompt{white-space:pre-wrap;background:#f6ecdd;border:1.5px dashed var(--wood);border-radius:10px;padding:14px;font:inherit;font-size:.92rem;line-height:1.6}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
details.fold{background:var(--card);border:1.5px solid var(--line);border-radius:14px;padding:6px 18px;margin:10px 0;box-shadow:0 2px 8px var(--shadow)}
details.fold summary{cursor:pointer;font-weight:900;padding:10px 0;color:var(--accent-dark);font-size:1.02rem}
.smallcards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px;margin:14px 0}
.smallcard{background:var(--card);border:1.5px solid var(--line);border-top:5px solid var(--amber);border-radius:14px;padding:14px 16px;box-shadow:0 3px 10px var(--shadow)}
.smallcard h3{margin:.1em 0 .4em;font-size:1.05rem}.smallcard ul,.smallcard ol{margin:.2em 0}
ol.steps li{margin:.5em 0}
ul{margin:.3em 0;padding-left:1.3em}
footer{color:var(--muted);font-size:.88rem;border-top:1.5px solid var(--line);margin-top:44px;padding-top:18px;line-height:1.6}
.hint{color:var(--muted);font-size:.93rem}
@media(max-width:640px){
 header.top{padding:8px 12px}
 header.top .wrap{gap:6px 10px}
 header.top nav{gap:4px 6px;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;max-width:100%}
 header.top nav::-webkit-scrollbar{display:none}
 header.top nav a{font-size:.78rem;padding:3px 7px;white-space:nowrap}
 main{padding:14px 12px 48px}
 .hero{padding:16px 14px 14px;border-radius:16px}
 .hero h1{font-size:1.45rem;margin:.2em 0 .18em}
 .hero .one{font-size:.92rem;margin:0 0 10px}
 .bignums{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
 .bignum{min-width:0;padding:8px 6px;border-radius:12px}
 .bignum b{font-size:1.45rem}
 .bignum span{font-size:.76rem}
 .bignum small{display:none}
 .wallentry{padding:12px 14px;gap:10px;margin:12px 0 8px}
 .wallentry .big{font-size:1.6rem;padding:6px 10px}
 .wallentry h2{font-size:1.15rem}
 .wallentry p{font-size:.86rem}
 .wallentry .go{margin-left:0;width:100%;text-align:center;padding:8px 16px}
 .two{grid-template-columns:1fr}
}

/* ===== CAVEDU unified lab layout v1 (2026-12-29, benchmark: Physical vla.html one-screen) =====
   Adapted to header.top + .crumb + .labhero + .playpanel; site accent colour kept.
   header 34px / title row single line / injected banners after lab / compact controls.
   No info-banner injection on this site today (lab.js only adds the #labVisits pill
   to the header); banner order rules kept so future injection lands after the lab. */
@media (min-width:641px){
 header.top{height:34px;padding:0 18px;overflow:hidden}
 header.top .wrap{max-width:1420px;height:30px;flex-wrap:nowrap;gap:14px}
 header.top .brand{font-size:15px;white-space:nowrap;flex:none;padding:0!important}
 header.top nav{flex:1 1 auto;min-width:0;flex-wrap:nowrap;gap:2px;overflow-x:auto;scrollbar-width:none}
 header.top nav::-webkit-scrollbar{display:none}
 header.top nav a{white-space:nowrap;max-height:28px;font-size:12.5px;padding:3px 7px}
 #labVisits{flex:none;font-size:11.5px!important;padding:2px 8px!important}
 main{display:flex;flex-direction:column;max-width:1420px;padding:0 18px 40px}
 main>*{order:10;min-width:0}
 main>.crumb{order:1}
 main>.labhero,main>.hero{order:2}
 main>.playpanel{order:3}
 main>.cavedu-info-banner{order:20!important}
 main>.tech-info-panel{order:21!important}
 main>footer{order:30}
 main>.hero{margin-top:10px}
 .crumb{margin:4px 0 0;font-size:12px;gap:12px;flex-wrap:nowrap;overflow:hidden;white-space:nowrap}
 .labhero{display:flex;align-items:center;gap:10px;flex-wrap:nowrap;max-height:38px;margin:4px 0 6px;padding:6px 14px;border-radius:12px;overflow:hidden}
 .labhero .tag{display:none}
 .labhero h1{flex:none;max-width:55%;margin:0;font-size:18px;line-height:1.3;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
 .labhero p{flex:1 1 auto;min-width:0;margin:0;font-size:12px;line-height:1.4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
 .labhero .chips{flex:none;flex-wrap:nowrap;margin:0}
 .labhero .chip{padding:1px 8px;font-size:11px;white-space:nowrap}
 .tabs{margin:4px 0 0;padding:3px;gap:5px;flex-wrap:nowrap;overflow-x:auto}
 .tabs button{padding:4px 10px;font-size:11.5px;white-space:nowrap}
 .labgrid,.grid{margin-top:6px;gap:12px}
 .panel{margin:12px 0;padding:16px 18px}
 .playpanel{margin:6px 0 12px;padding:12px 16px}
 .playpanel>h2{margin:0 0 4px;font-size:15px;border-left-width:4px;padding-left:8px}
 .playpanel canvas{display:block;width:min(880px,100%);margin:6px auto 0}
 .playpanel .controls{margin-top:10px;gap:8px 18px}
 .ctl label{font-size:12.5px;margin-bottom:2px}
 .ctl input[type=range]{height:24px}
 .ctl select{padding:6px 9px}
 .metrics{margin-top:10px;gap:8px}
 .metric{padding:8px 12px}
 .metric b{font-size:1.25rem}
 .verdict{margin-top:10px;padding:9px 14px}
 .playpanel .hint{margin:8px 0 0;font-size:12.5px}
}
"""

LABJS = r"""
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

/* Per-lab mischievous easter eggs (assets/fun-eggs-maker.js, daily batches) */
(function(){
 if(!/\/labs\/[^/]+\.html$/.test(location.pathname))return;
 var s=document.createElement("script");
 s.src="../assets/fun-eggs-maker.js?v=2";
 document.head.appendChild(s);
})();
"""

# ---------- A 機構與運動 ----------
lab(slug="four-bar-linkage",cat="mech",title="四連桿機構：桿長決定軌跡",
 goal="用四支桿的長度預測輸出桿會不會整圈轉、軌跡長什麼樣。",
 mis="連桿只是把東西連起來，長短差不多就好。",q="把曲柄拉長到不能整圈轉時，機構會卡在哪裡？",time="25 分鐘",
 mat="冰棒棍或壓克力條、兩腳釘、紙板底座、尺",safe="鑽孔先固定材料；兩腳釘尖端朝下收好。",
 close="桿長不是裝飾，它直接決定機構能不能動、怎麼動。",
 hint="拖動四支桿長與曲柄角度，看連桿點（紅點）掃出的軌跡與死點。",
 controls=[R("a","曲柄 a",20,90,1,40," mm"),R("b","連桿 b",60,180,1,120," mm"),R("c","搖桿 c",40,140,1,90," mm"),R("d","機架 d（兩固定軸距離）",80,180,1,130," mm"),R("ang","曲柄角度",0,360,1,40,"°")],
 js=r"""
function playBtn(label,cb){var b=document.createElement("button");b.type="button";b.className="copybtn";b.textContent=label;
 b.style.cssText="font-size:1.05rem;padding:10px 22px;margin:6px 0";b.onclick=function(){cb(b)};
 document.querySelector(".controls").appendChild(b);return b}

var playing=true,angState=40,lastT=0,mkey="";
var COL={a:"#d63c14",b:"#1e8a4c",c:"#1668b4",d:"#7a4a21"};
playBtn("⏸ 暫停運轉",function(b){playing=!playing;b.textContent=playing?"⏸ 暫停運轉":"▶ 開始運轉"});
function solve(a,b,c,d,th){var ax=a*Math.cos(th),ay=a*Math.sin(th);var dx=d-ax,dy=-ay;var dist=Math.hypot(dx,dy);
 if(dist>b+c||dist<Math.abs(b-c)||dist===0)return null;var t=(b*b-c*c+dist*dist)/(2*dist);var h=Math.sqrt(Math.max(0,b*b-t*t));
 var ux=dx/dist,uy=dy/dist;return{ax:ax,ay:ay,bx:ax+t*ux-h*uy,by:ay+t*uy+h*ux}}
function bar(x1,y1,x2,y2,color,label){line(x1,y1,x2,y2,color,11);line(x1,y1,x2,y2,"rgba(255,255,255,.35)",3);
 circ(x1,y1,8,"#fffdf8",color);circ(x2,y2,8,"#fffdf8",color);
 var mx=(x1+x2)/2,my=(y1+y2)/2;circ(mx,my,13,color);txt(label,mx,my+6,"#fff","center",16)}
function update(){var a=v("a"),b=v("b"),c=v("c"),d=v("d"),th=angState*Math.PI/180;
 var lens=[a,b,c,d].slice().sort(function(x,y){return x-y});var grashof=lens[0]+lens[3]<=lens[1]+lens[2];
 var ok=0;for(var i=0;i<360;i++)if(solve(a,b,c,d,i*Math.PI/180))ok++;
 clear();var ox=150,oy=225,sc=1.5;
 // 軌跡
 ctx.strokeStyle="rgba(214,60,20,.55)";ctx.lineWidth=2.5;ctx.setLineDash([6,5]);ctx.beginPath();var started=false;
 for(var j=0;j<=360;j+=2){var s2=solve(a,b,c,d,j*Math.PI/180);if(!s2){started=false;continue}
  var mx=ox+sc*(s2.ax+s2.bx)/2,my=oy-sc*(s2.ay+s2.by)/2;started?ctx.lineTo(mx,my):ctx.moveTo(mx,my);started=true}
 ctx.stroke();ctx.setLineDash([]);
 // 機架 d（地面）
 rect(ox-34,oy+16,sc*d+68,12,"#c9a876");
 bar(ox,oy,ox+sc*d,oy,COL.d,"d");
 var s=solve(a,b,c,d,th);
 if(s){
  bar(ox+sc*s.bx,oy-sc*s.by,ox+sc*d,oy,COL.c,"c");
  bar(ox+sc*s.ax,oy-sc*s.ay,ox+sc*s.bx,oy-sc*s.by,COL.b,"b");
  bar(ox,oy,ox+sc*s.ax,oy-sc*s.ay,COL.a,"a");
  circ(ox+sc*(s.ax+s.bx)/2,oy-sc*(s.ay+s.by)/2,7,"#d63c14","#fff");
 }else txt("此角度組裝不起來（死點）",360,70,"#b23a2a","center",18);
 // 圖例：顏色對應
 var names=[["a","曲柄 a "+a+" mm"],["b","連桿 b "+b+" mm"],["c","搖桿 c "+c+" mm"],["d","機架 d "+d+" mm"]];
 names.forEach(function(n,i){var x=470,y=44+i*30;circ(x,y-5,11,COL[n[0]]);txt(n[0],x,y+1,"#fff","center",13);
  txt(n[1],x+20,y+1,COL[n[0]],"left",15)});
 txt("紅點＝連桿中點，虛線＝它的軌跡",470,44+4*30+6,"#6f6259","left",13);
 var key=[a,b,c,d].join(",");
 if(key!==mkey){mkey=key;
  metrics([["Grashof s+l ≤ p+q",(lens[0]+lens[3])+" ≤ "+(lens[1]+lens[2])+(grashof?" 成立":" 不成立")],
   ["曲柄可達角度",fmt(ok/3.6,0)+" %"],["目前曲柄角度",fmt(angState,0)+"°"]]);
  verdict(grashof&&ok>350?"四根桿顏色對照圖例看：紅色曲柄 a 整圈轉，藍色搖桿 c 來回擺——雨刷、搖頭風扇就是它。":
   ok<360?"有些角度組裝不起來（死點），動畫會卡住——實作要飛輪或彈簧幫忙過點。":"可動，但搖桿只擺不轉。",ok<300?"bad":ok<360?"warn":"");}
}
function frame(ts){var dt=Math.min(0.05,(ts-lastT)/1000||0);lastT=ts;
 if(playing){angState=(angState+dt*70)%360;var el=document.getElementById("ang");
  if(el){el.value=angState;var o=document.getElementById("ang-val");if(o)o.textContent=Math.round(angState)+"°"}}
 update();requestAnimationFrame(frame)}
document.addEventListener("input",function(e){if(e.target.id==="ang")angState=parseFloat(e.target.value)});
requestAnimationFrame(frame);
""")

lab(slug="gear-ratio-torque",cat="mech",title="齒輪比與扭力：快與力只能換",
 goal="用齒數算出輸出轉速與扭力，替小車選對減速比。",
 mis="齒輪只改變速度，力量不會變。",q="爬坡車和競速車，齒輪比應該往哪邊調？為什麼？",time="20 分鐘",
 mat="齒輪組或樂高齒輪、小馬達、電池盒、轉速計 App",safe="齒輪咬合處不要伸手指；長髮綁好。",
 close="齒輪不創造能量，它只是把轉速換成扭力，或反過來。",
 hint="換主動／從動齒數，看輸出轉速與扭力如何此消彼長（含 92% 傳動效率）。",
 controls=[R("z1","主動齒輪齒數",8,40,1,12," 齒"),R("z2","從動齒輪齒數",8,60,1,36," 齒"),R("rpm","馬達轉速",60,600,10,300," rpm"),R("tq","馬達扭力",0.1,2,0.1,0.5," N·m")],
 js=r"""
function playBtn(label,cb){var b=document.createElement("button");b.type="button";b.className="copybtn";b.textContent=label;
 b.style.cssText="font-size:1.05rem;padding:10px 22px;margin:6px 0";b.onclick=function(){cb(b)};
 document.querySelector(".controls").appendChild(b);return b}

var playing=true,phase=0,lastT=0,mkey="";
playBtn("⏸ 暫停轉動",function(b){playing=!playing;b.textContent=playing?"⏸ 暫停轉動":"▶ 開始轉動"});
function gearDraw(x,y,r,teeth,color,ang,label){
 ctx.save();ctx.translate(x,y);ctx.rotate(ang);
 var ro=r+Math.max(5,r*0.14),ri=r-Math.max(4,r*0.11),step=2*Math.PI/teeth;
 ctx.beginPath();
 for(var i=0;i<teeth;i++){var a=i*step;
  var pts=[[ri,a],[ro,a+step*0.18],[ro,a+step*0.42],[ri,a+step*0.6]];
  pts.forEach(function(q,j){var px=Math.cos(q[1])*q[0],py=Math.sin(q[1])*q[0];(i===0&&j===0)?ctx.moveTo(px,py):ctx.lineTo(px,py)});}
 ctx.closePath();var g=ctx.createRadialGradient(-r*0.3,-r*0.3,r*0.1,0,0,ro);
 g.addColorStop(0,"#fff3d6");g.addColorStop(0.55,color);g.addColorStop(1,"#7a3c14");
 ctx.fillStyle=g;ctx.fill();ctx.strokeStyle="#5b3418";ctx.lineWidth=2;ctx.stroke();
 circ(0,0,r*0.72,"rgba(255,253,248,.35)","rgba(91,52,24,.5)");
 for(var k=0;k<5;k++){var sa=k/5*2*Math.PI;circ(Math.cos(sa)*r*0.45,Math.sin(sa)*r*0.45,Math.max(4,r*0.13),"#fffdf8","rgba(91,52,24,.6)")}
 circ(0,0,Math.max(7,r*0.2),"#8a5a33","#4a2c14");circ(0,0,3.5,"#2b1d12");
 line(0,0,r*0.68,0,"#b23a2a",4);circ(r*0.68,0,4,"#b23a2a");
 ctx.restore();
 // 軸承座
 ctx.fillStyle="#6f6259";ctx.fillRect(x-16,y+ro+2,32,10);ctx.fillRect(x-4,y+ro+12,8,26);
 txt(label,x,y+ro+58,"#2b2622","center",14);
}
function update(){var z1=v("z1"),z2=v("z2"),rpm=v("rpm"),tq=v("tq");
 var z3=12,z4=36,ratio1=z2/z1,ratio2=z4/z3,ratio=ratio1*ratio2,eff=Math.pow(0.92,2);
 var outRpm=rpm/ratio,outTq=tq*ratio*eff;
 clear();
 var sc=Math.min(1.25,560/(z1+z2+z3+z4)); // px per tooth-ish
 var r1=z1*sc,r2=z2*sc,r3=z3*sc,r4=z4*sc,y=168;
 var x1=96,x2=x1+r1+r2,x3=x2+r3+r4;
 // 底座
 rect(40,300,640,14,"#8a5a33");txt("三根軸、兩級減速（概念示範）",360,42,"#9a4416","center",16);
 gearDraw(x2,y,r2,z2,"#e08a3c",-phase/ratio1+Math.PI/z2,"軸2 中間 "+z2+" 齒");
 gearDraw(x2,y,r3,z3,"#3f7d5a",-phase/ratio1,""); // 同軸小齒輪（前層）
 gearDraw(x1,y,r1,z1,"#f2b134",phase,"軸1 馬達 "+z1+" 齒");
 gearDraw(x3,y,r4,z4,"#2f6f8f",phase/ratio,"軸3 輸出 "+z4+" 齒");
 txt("同軸小齒輪 "+z3+" 齒",x2,86,"#3f7d5a","center",13);
 txt("↻ "+fmt(rpm,0)+" rpm",x1,64,"#b8860b","center",15);
 txt("↻ "+fmt(outRpm,0)+" rpm",x3,64,"#2f6f8f","center",15);
 var key=[z1,z2,rpm,tq].join(",");
 if(key!==mkey){mkey=key;
  metrics([["第一級減速",fmt(ratio1,2)+" : 1"],["第二級減速",fmt(ratio2,2)+" : 1"],
   ["總減速比",fmt(ratio,1)+" : 1"],["輸出轉速",fmt(outRpm,0)+" rpm"],
   ["輸出扭力（兩級效率 85%）",fmt(outTq,2)+" N·m"]]);
  verdict("馬達轉 "+fmt(ratio,1)+" 圈，輸出軸才轉 1 圈；扭力約放大 "+fmt(ratio*eff,1)+" 倍。齒輪箱就是這樣一級一級疊出來的——爬坡車要大減速比，競速車反過來。",ratio<2?"warn":"");}
}
function frame(ts){var dt=Math.min(0.05,(ts-lastT)/1000||0);lastT=ts;
 if(playing)phase+=dt*v("rpm")*2*Math.PI/60*0.35; // 放慢看得清嚙合
 update();requestAnimationFrame(frame)}
requestAnimationFrame(frame);
""")

lab(slug="cam-follower",cat="mech",title="凸輪與從動件：旋轉變升降",
 goal="看懂凸輪輪廓如何決定從動件的升程曲線與速度。",
 mis="旋轉只能變旋轉，要升降就得用馬達正反轉。",q="哪種凸輪會讓從動件「慢慢升、突然掉」？用在哪裡？",time="25 分鐘",
 mat="厚紙板或木片、竹籤軸、吸管從動件、剪刀",safe="剪厚紙板用力方向朝外；軸端磨平防刺。",
 close="凸輪把「時間順序」刻進形狀裡，轉一圈就是一套動作程式。",
 hint="選凸輪型式、調升程與轉速，看輪廓（左）與升程曲線（右）一起變。",
 controls=[S("type","凸輪型式",[["ecc","偏心圓（平滑升降）"],["snail","蝸牛凸輪（慢升快降）"],["lobe3","三葉凸輪（一圈升降三次）"]]),
  R("lift","最大升程",5,40,1,24," mm"),R("base","基圓半徑",30,70,1,45," mm"),R("rpm","轉速",10,240,5,60," rpm")],
 js=r"""
function playBtn(label,cb){var b=document.createElement("button");b.type="button";b.className="copybtn";b.textContent=label;
 b.style.cssText="font-size:1.05rem;padding:10px 22px;margin:6px 0";b.onclick=function(){cb(b)};
 document.querySelector(".controls").appendChild(b);return b}

var playing=true,phase=0,lastT=0,mkey="";
playBtn("⏸ 暫停轉動",function(b){playing=!playing;b.textContent=playing?"⏸ 暫停轉動":"▶ 按下去轉起來"});
function liftAt(type,th,L){th=((th%(2*Math.PI))+2*Math.PI)%(2*Math.PI);
 if(type==="ecc")return L*(1-Math.cos(th))/2;
 if(type==="lobe3")return L*(1-Math.cos(3*th))/2;
 return th<5.6?L*th/5.6:L*(1-(th-5.6)/(2*Math.PI-5.6))}
function update(){var type=sv("type"),L=v("lift"),base=v("base"),rpm=v("rpm");var om=rpm*2*Math.PI/60;
 var lift=liftAt(type,phase,L);
 var vmax=0;for(var i=0;i<360;i++){var dd=(liftAt(type,(i+1)/360*2*Math.PI,L)-liftAt(type,i/360*2*Math.PI,L))/(2*Math.PI/360);vmax=Math.max(vmax,Math.abs(dd)*om)}
 clear();var cx=185,cy=205,sc=1.45;
 // 凸輪（旋轉中）
 ctx.beginPath();
 for(var j=0;j<=180;j++){var a=j/180*2*Math.PI,r=(base+liftAt(type,a-Math.PI/2+phase,L))*sc;
  var x=cx+Math.cos(a)*r,y=cy-Math.sin(a)*r;j?ctx.lineTo(x,y):ctx.moveTo(x,y)}
 ctx.closePath();var g=ctx.createRadialGradient(cx-30,cy-30,10,cx,cy,(base+L)*sc);
 g.addColorStop(0,"#ffd9a8");g.addColorStop(1,"#c75b26");ctx.fillStyle=g;ctx.fill();
 ctx.strokeStyle="#7a3c14";ctx.lineWidth=3;ctx.stroke();
 // 標記點看得出在轉
 var ma=phase;circ(cx+Math.cos(ma)*base*sc*0.62,cy-Math.sin(ma)*base*sc*0.62,7,"#b23a2a","#fff");
 circ(cx,cy,10,"#8a5a33","#4a2c14");txt("軸",cx,cy+34,"#2b2622","center",13);
 txt(playing?"↻ 轉動中 "+fmt(rpm,0)+" rpm":"已暫停",cx,36,playing?"#1e8a4c":"#b23a2a","center",16);
 // 從動件：滾子+桿+彈簧+導座
 var contactY=cy-(base+lift)*sc,rollerY=contactY-11;
 circ(cx,rollerY,11,"#1668b4","#0d3d68");circ(cx,rollerY,4,"#fff");
 line(cx,rollerY-11,cx,rollerY-96,"#1668b4",9);
 rect(cx-30,rollerY-118,60,22,"#1668b4");txt("從動件",cx,rollerY-102,"#fff","center",13);
 // 彈簧（壓縮量隨升程）
 ctx.strokeStyle="#1e8a4c";ctx.lineWidth=3;ctx.beginPath();
 var sy0=52,sy1=rollerY-118;for(var k2=0;k2<=24;k2++){var yy=sy0+(sy1-sy0)*k2/24;
  var xx=cx+(k2%2?16:-16)*(k2===0||k2===24?0:1);k2?ctx.lineTo(xx,yy):ctx.moveTo(xx,yy)}ctx.stroke();
 rect(cx-42,40,84,12,"#6f6259");txt("導座",cx+52,52,"#6f6259","left",13);
 // 升程箭頭
 line(cx+95,cy-base*sc,cx+95,contactY,"#d63c14",3);
 txt("升程 "+fmt(lift,1)+" mm",cx+104,(cy-base*sc+contactY)/2+5,"#d63c14","left",14);
 // 升程曲線＋目前點
 var Lx=430,Rx=695,T=60,B=300;line(Lx,T,Lx,B,"#8a5a33",2);line(Lx,B,Rx,B,"#8a5a33",2);
 ctx.strokeStyle="#1668b4";ctx.lineWidth=2.5;ctx.beginPath();
 for(var k=0;k<=120;k++){var p=liftAt(type,k/120*2*Math.PI,L);
  var X=Lx+(Rx-Lx)*k/120,Y=B-(B-T)*p/45;k?ctx.lineTo(X,Y):ctx.moveTo(X,Y)}ctx.stroke();
 var cur=((phase%(2*Math.PI))+2*Math.PI)%(2*Math.PI);
 circ(Lx+(Rx-Lx)*cur/(2*Math.PI),B-(B-T)*lift/45,6,"#d63c14","#fff");
 txt("升程曲線（轉一圈）",Lx,T-14,"#1668b4");txt("0°",Lx,B+22);txt("360°",Rx-36,B+22);
 var key=[type,L,base,rpm].join(",");
 if(key!==mkey){mkey=key;
  metrics([["最大升程",fmt(L,0)+" mm"],["從動件最高速度",fmt(vmax,0)+" mm/s"],
   ["每分鐘升降",fmt(rpm*(type==="lobe3"?3:1),0)+" 次"]]);
  verdict(type==="snail"?"蝸牛凸輪慢升快降：看從動件慢慢爬上去、突然掉下來，玩具敲擊就是這種節奏。":
   vmax>400?"升程速度很高，從動件可能跳離凸輪面（靠彈簧壓緊）。":"旋轉變升降：凸輪轉一圈，從動件照輪廓升降一次。",vmax>400?"warn":"");}
}
function frame(ts){var dt=Math.min(0.05,(ts-lastT)/1000||0);lastT=ts;
 if(playing)phase+=dt*v("rpm")*2*Math.PI/60;
 update();requestAnimationFrame(frame)}
requestAnimationFrame(frame);
""")

lab(slug="pulley-system",cat="mech",title="滑輪組省力：省力不省功",
 goal="算出滑輪組的拉力、繩長與做功，理解省力的代價。",
 mis="滑輪省力又省功，拉起來輕鬆就是賺到。",q="拉力變成 1/4 時，手要拉多長的繩子？",time="20 分鐘",
 mat="滑輪 2–4 個、繩子、彈簧秤、重物（水瓶）",safe="重物下方不要站人；繩子檢查磨損。",
 close="省力必費距離，能量帳永遠要平。",
 hint="加動滑輪、調載重與高度，看拉力下降但繩長等比例增加。",
 controls=[R("kg","載重",5,100,1,40," kg"),R("n","支撐繩段數",1,8,1,4," 段"),R("h","吊起高度",1,5,0.5,2," m"),R("eff","每顆滑輪效率",80,99,1,95," %")],
 js=r"""
function playBtn(label,cb){var b=document.createElement("button");b.type="button";b.className="copybtn";b.textContent=label;
 b.style.cssText="font-size:1.05rem;padding:10px 22px;margin:6px 0";b.onclick=function(){cb(b)};
 document.querySelector(".controls").appendChild(b);return b}

var playing=true,prog=0,dir=1,lastT=0,mkey="";
playBtn("⏸ 暫停拉繩",function(b){playing=!playing;b.textContent=playing?"⏸ 暫停拉繩":"▶ 開始拉繩"});
function wheel(x,y,r,ang,color){circ(x,y,r,"#f6ecdd",color);ctx.lineWidth=4;ctx.strokeStyle=color;
 ctx.beginPath();ctx.arc(x,y,r-4,0,7);ctx.stroke();
 for(var i=0;i<4;i++){var a=ang+i*Math.PI/2;line(x,y,x+Math.cos(a)*(r-5),y+Math.sin(a)*(r-5),color,3)}
 circ(x,y,5,"#2b1d12")}
function update(){var kg=v("kg"),n=Math.round(v("n")),h=v("h"),eff=v("eff")/100;var W=kg*9.8;
 var pulleys=Math.ceil(n/2),effTotal=Math.pow(eff,pulleys);
 var pull=W/(n*effTotal),rope=h*n,workOut=W*h,workIn=pull*rope;
 clear();
 // 天花板樑
 rect(60,26,600,18,"#8a5a33");for(var hx=80;hx<650;hx+=36)line(hx,26,hx-12,10,"#c9a876",3);
 txt("固定樑（天花板）",360,20,"#8a5a33","center",13);
 var liftPx=prog*86; // 動畫吊起高度 px
 var topY=78,botY=252-liftPx;
 var cx=300,spread=Math.min(46,300/Math.max(2,n)),x0=cx-spread*(n-1)/2;
 var xs=[];for(var i=0;i<n;i++)xs.push(x0+i*spread);
 // 繩索：段段相連，虛線流動表示拉繩
 ctx.strokeStyle="#b8860b";ctx.lineWidth=3.5;ctx.setLineDash([9,6]);ctx.lineDashOffset=-prog*260;
 ctx.beginPath();ctx.moveTo(xs[0],44);
 for(var i2=0;i2<n;i2++){ctx.lineTo(xs[i2],botY-24);if(i2<n-1)ctx.lineTo(xs[i2+1],topY)}
 ctx.lineTo(612,150);ctx.stroke();ctx.setLineDash([]);
 // 定滑輪（上排）與動滑輪（下排，隨載重升降）
 for(var i3=0;i3<n;i3+=2)wheel(xs[i3],topY,19,prog*4,"#1668b4");
 for(var i4=1;i4<n;i4+=2)wheel(xs[i4],botY-24,19,-prog*4,"#d63c14");
 if(n===1)wheel(xs[0],topY,19,prog*4,"#1668b4");
 txt("藍＝定滑輪（只改方向）",86,84,"#1668b4","left",14);
 txt("紅＝動滑輪（跟著載重走，省力）",86,108,"#d63c14","left",14);
 // 載重
 var loadY=n===1?botY-10:botY+6;
 rect(cx-58,loadY,116,56,"#c75b26");rect(cx-58,loadY,116,12,"#9a4416");
 txt(kg+" kg",cx,loadY+38,"#fff","center",19);
 line(cx,loadY-14,cx,loadY,"#2b2622",4);
 // 拉力端
 txt("👋 拉力 "+fmt(pull,0)+" N",612,140,"#1e8a4c","center",16);
 txt("（約 "+fmt(pull/9.8,1)+" kg 的力）",612,162,"#1e8a4c","center",13);
 txt("支撐繩 "+n+" 段 → 拉力約 1/"+n,360,338,"#9a4416","center",16);
 // 高度標尺
 line(120,loadY+56,120,308,"#6f6259",2);txt("已吊起 "+fmt(prog*h,2)+" / "+fmt(h,1)+" m",126,(loadY+308)/2,"#6f6259","left",13);
 var key=[kg,n,h,eff].join(",");
 if(key!==mkey){mkey=key;
  metrics([["載重重量",fmt(W,0)+" N"],["需要拉力",fmt(pull,1)+" N"],
   ["要拉的繩長",fmt(rope,1)+" m"],["做功 輸入 vs 輸出",fmt(workIn,0)+" J vs "+fmt(workOut,0)+" J"]]);
  verdict(n===1?"只有定滑輪：拉力不省（還多摩擦），好處是往下拉比較順手。加動滑輪才省力。":
   "支撐繩 "+n+" 段，拉力省到約 1/"+n+"；代價是繩子要拉 "+n+" 倍長，功一點沒省，摩擦還多吃 "+fmt(workIn-workOut,0)+" J。",n===1?"warn":"");}
}
function frame(ts){var dt=Math.min(0.05,(ts-lastT)/1000||0);lastT=ts;
 if(playing){prog+=dir*dt*0.22;if(prog>1){prog=1;dir=-1}if(prog<0){prog=0;dir=1}}
 update();requestAnimationFrame(frame)}
requestAnimationFrame(frame);
""")

lab(slug="spring-launcher",cat="mech",title="彈簧儲能發射：射程與安全距離",
 goal="用彈簧位能與拋體公式預測射程，並劃出安全距離。",
 mis="彈簧拉越滿越好，反正越遠越厲害。",q="壓縮量加倍，射程變幾倍？為什麼不是兩倍？",time="25 分鐘",
 mat="彈簧或橡皮筋、紙杯發射器、軟球（泡棉）、捲尺",safe="只射軟球、朝空曠處；安全距離內不站人；不對人發射。",
 close="先算射程再拉彈簧，安全距離是設計的一部分。",
 hint="調彈簧常數、壓縮量、球重與角度，看初速、射程與建議安全距離。",
 controls=[R("k","彈簧常數 k",50,1000,10,300," N/m"),R("x","壓縮量",2,20,0.5,10," cm"),R("m","球質量",20,500,10,100," g"),R("ang","發射角度",15,75,1,45,"°")],
 js=r"""
function playBtn(label,cb){var b=document.createElement("button");b.type="button";b.className="copybtn";b.textContent=label;
 b.style.cssText="font-size:1.05rem;padding:10px 22px;margin:6px 0";b.onclick=function(){cb(b)};
 document.querySelector(".controls").appendChild(b);return b}

var state="ready",tAnim=0,lastT=0,mkey="";
playBtn("🚀 發射！",function(b){if(state!=="fly"){state="compress";tAnim=0;b.textContent="🚀 發射！"}});
function springCoil(x1,y1,x2,y2,coils,amp,color){ctx.strokeStyle=color;ctx.lineWidth=4;ctx.beginPath();
 var dx=x2-x1,dy=y2-y1,len=Math.hypot(dx,dy),ux=dx/len,uy=dy/len,px=-uy,py=ux;
 for(var i=0;i<=coils*8;i++){var t=i/(coils*8),off=(i===0||i===coils*8)?0:Math.sin(t*coils*2*Math.PI)*amp;
  var x=x1+dx*t+px*off,y=y1+dy*t+py*off;i?ctx.lineTo(x,y):ctx.moveTo(x,y)}ctx.stroke()}
function update(){var k=v("k"),x=v("x")/100,m=v("m")/1000,ang=v("ang"),th=ang*Math.PI/180;var eta=0.8;
 var E=0.5*k*x*x,vel=Math.sqrt(2*E*eta/m),range=vel*vel*Math.sin(2*th)/9.8;
 var hmax=Math.pow(vel*Math.sin(th),2)/(2*9.8),force=k*x,safe=range*1.5+2;
 clear();var Lx=92,B=302,Rx=684,T=46;
 var maxR=Math.max(10,safe*1.05),maxH=Math.max(3,hmax*1.35);
 function SX(px){return Lx+(Rx-Lx)*px/maxR} function SY(py){return B-(B-T)*py/maxH}
 // 安全區
 rect(SX(range),B-6,SX(safe)-SX(range),6,"#f2b134");
 txt("安全距離 "+fmt(safe,1)+" m 內不站人",SX((range+safe)/2),B+26,"#9a4416","center",13);
 line(Lx,B,Rx,B,"#8a5a33",4);
 for(var gx=0;gx<=maxR;gx+=2){line(SX(gx),B,SX(gx),B+7,"#8a5a33",2);txt(gx+"m",SX(gx),B+22,"#6f6259","center",11)}
 // 預測軌跡（虛線）
 ctx.strokeStyle="rgba(214,60,20,.5)";ctx.lineWidth=2.5;ctx.setLineDash([7,6]);ctx.beginPath();
 for(var j=0;j<=60;j++){var px=range*j/60,py=px*Math.tan(th)-9.8*px*px/(2*vel*vel*Math.cos(th)*Math.cos(th));
  var X=SX(px),Y=SY(Math.max(0,py));j?ctx.lineTo(X,Y):ctx.moveTo(X,Y)}ctx.stroke();ctx.setLineDash([]);
 // 發射器：底座+斜管+彈簧
 var comp=state==="compress"?Math.min(1,tAnim/0.7):state==="ready"?0.55:0;
 var tubeLen=64,tx=Lx+Math.cos(th)*tubeLen,ty=B-Math.sin(th)*tubeLen;
 line(Lx-26,B,Lx+30,B,"#6f6259",8);
 ctx.strokeStyle="#1668b4";ctx.lineWidth=15;ctx.lineCap="round";
 ctx.beginPath();ctx.moveTo(Lx,B);ctx.lineTo(tx,ty);ctx.stroke();ctx.lineCap="butt";
 var back=comp*x*220; // 壓縮位移 px（示意）
 var bx=tx-Math.cos(th)*(8+back),by=ty+Math.sin(th)*(8+back);
 springCoil(Lx+Math.cos(th)*8,B-Math.sin(th)*8,bx,by,7,9,"#1e8a4c");
 txt("彈簧 k="+fmt(k,0),Lx-6,B-58,"#1e8a4c","left",13);
 txt(ang+"°",Lx+44,B-8,"#1668b4","left",14);
 // 球：待發 / 飛行
 var ballX,ballY;
 if(state==="fly"){var t=tAnim,px2=vel*Math.cos(th)*t,py2=vel*Math.sin(th)*t-4.9*t*t;
  if(py2<=0&&t>0.1){state="landed";tAnim=0;px2=range;py2=0}
  ballX=SX(px2);ballY=SY(Math.max(0,py2));
  // 尾跡
  ctx.strokeStyle="#d63c14";ctx.lineWidth=3;ctx.beginPath();
  for(var s2=0;s2<=20;s2++){var tt=t*s2/20,qx=vel*Math.cos(th)*tt,qy=Math.max(0,vel*Math.sin(th)*tt-4.9*tt*tt);
   s2?ctx.lineTo(SX(qx),SY(qy)):ctx.moveTo(SX(qx),SY(qy))}ctx.stroke();
  txt(fmt(px2,1)+" m",ballX,ballY-22,"#d63c14","center",14);
 }else{ballX=bx+Math.cos(th)*12;ballY=by-Math.sin(th)*12;
  if(state==="landed"){ballX=SX(range);ballY=B-11;txt("落點 "+fmt(range,1)+" m 🎯",ballX,B-30,"#d63c14","center",15)}}
 circ(ballX,ballY,11,"#d63c14","#7a1f0d");circ(ballX-3,ballY-3,3.5,"#ffb59d");
 txt(state==="compress"?"壓縮中…儲能 ½kx²":state==="fly"?"飛行中！初速 "+fmt(vel,1)+" m/s":
     state==="landed"?"落地！再按發射玩一次":"調好參數，按「發射！」",360,34,"#9a4416","center",16);
 var key=[k,x,m,ang].join(",");
 if(key!==mkey){mkey=key;
  metrics([["彈簧位能 ½kx²",fmt(E,2)+" J"],["初速（效率 80%）",fmt(vel,1)+" m/s"],
   ["射程",fmt(range,1)+" m"],["最高點",fmt(hmax,1)+" m"],["壓到底拉力",fmt(force,0)+" N"]]);
  verdict(force>120?"壓到底要 "+fmt(force,0)+" N（約 "+fmt(force/9.8,0)+" kg），手拉不動也危險——換軟彈簧或加槓桿。":
   "射程約 "+fmt(range,1)+" m，場地留 "+fmt(safe,1)+" m；壓縮量加倍，能量變 4 倍，射程約變 4 倍。",force>120?"bad":"");}
}
function frame(ts){var dt=Math.min(0.05,(ts-lastT)/1000||0);lastT=ts;tAnim+=dt;
 if(state==="compress"&&tAnim>=0.7){state="fly";tAnim=0}
 if(state==="landed"&&tAnim>2.2){state="ready";tAnim=0}
 update();requestAnimationFrame(frame)}
requestAnimationFrame(frame);
""")

lab(slug="truss-load",cat="mech",title="桁架結構載重：斜撐才是主角",
 goal="比較斜撐數量與桿件粗細對桁架載重與變形的影響。",
 mis="材料越多越堅固，堆滿就對了。",q="同樣多的材料，為什麼三角形比四邊形穩？",time="30 分鐘",
 mat="竹籤或冰棒棍、熱熔膠、砝碼或水瓶、秤",safe="熱熔膠小心燙；載重測試時手不要伸到結構下方。",
 close="結構的強度來自形狀與力路徑，不是材料總量。",
 hint="加減斜撐、換桿件粗細、加重載重，看承載上限、變形與安全係數。",
 controls=[R("diag","斜撐數量",0,10,1,4," 支"),R("thick","桿件厚度",3,12,0.5,6," mm"),R("load","載重",1,60,1,15," kg"),R("span","跨距",40,160,10,100," cm")],
 js=r"""
function update(){var d=v("diag"),t=v("thick"),load=v("load"),span=v("span");
 var cap=(6+26*(1-Math.exp(-d/3.2)))*Math.pow(t/6,2)*Math.pow(100/span,1.6); // kg 承載上限模型
 var sf=cap/load,defl=load/cap*span*0.045,matKg=(8+d)*span/100*0.028*Math.pow(t/6,2);
 clear();var x0=90,x1=630,yT=110,yB=250,sag=Math.min(46,defl*1.4);
 line(x0,yT,x1,yT,"#8a5a33",6);ctx.strokeStyle="#8a5a33";ctx.lineWidth=6;ctx.beginPath();
 ctx.moveTo(x0,yB);ctx.quadraticCurveTo((x0+x1)/2,yB+sag,x1,yB);ctx.stroke();
 var panels=6;for(var i=0;i<=panels;i++){var x=x0+(x1-x0)*i/panels;line(x,yT,x,yB+sag*Math.sin(Math.PI*i/panels),"#b8860b",3)}
 for(var j=0;j<d;j++){var px=x0+(x1-x0)*(j%panels)/panels,pw=(x1-x0)/panels;
  if(j%2===0)line(px,yT,px+pw,yB,"#c75b26",4);else line(px,yB,px+pw,yT,"#c75b26",4)}
 line(x0,yB,x0-16,yB+34,"#2b2622",4);line(x1,yB,x1+16,yB+34,"#2b2622",4);
 var mx=(x0+x1)/2;line(mx,yB+sag,mx,yB+sag+34,"#b23a2a",3);rect(mx-34,yB+sag+34,68,30,sf<1?"#b23a2a":"#3f7d5a");
 txt(load+" kg",mx,yB+sag+55,"#fff","center",15);
 metrics([["預估承載上限",fmt(cap,1)+" kg"],["安全係數",fmt(sf,2)],["中點下沉約",fmt(defl,1)+" mm"],
  ["材料用量約",fmt(matKg,2)+" kg"],["載重/材料比",fmt(load/matKg,0)+" kg/kg"]]);
 verdict(sf<1?"載重超過承載上限——會垮。先加斜撐（便宜有效），再考慮加粗桿件。":
  sf<1.5?"勉強撐住但安全係數太低，實作誤差就可能壓垮，工程上通常要 ≥2。":
  d===0?"沒有斜撐的四邊形會側向變形（機構），這正是桁架要用三角形的原因。":"斜撐把力分散到每支桿，安全係數健康。",sf<1?"bad":sf<1.5?"warn":"");
}
""")

# ---------- B 電路與電子 ----------
lab(slug="led-resistor",cat="circuit",title="LED 電阻計算：歐姆定律保命",
 goal="用歐姆定律選出 LED 限流電阻，看電流與亮度。",
 mis="LED 直接接電池就好，亮就代表沒問題。",q="5V 接紅光 LED 不加電阻，為什麼一下就燒？",time="20 分鐘",
 mat="LED、電阻包、電池盒或 USB 5V、麵包板、三用電表",safe="先斷電再改線；LED 燒掉前會發燙，聞到味道立刻斷電。",
 close="電阻不是配角，它決定 LED 的電流與壽命。",
 hint="調電源、LED 顏色、目標電流與實際選用的標準電阻，看真實電流。",
 controls=[R("vs","電源電壓",3,12,0.5,5," V"),S("color","LED 顏色（順向電壓）",[["2.0","紅光 Vf=2.0V"],["2.2","綠光 Vf=2.2V"],["3.2","藍光 Vf=3.2V"],["3.2","白光 Vf=3.2V"]]),
  R("target","目標電流",5,30,1,15," mA"),S("r","實際選用電阻",[["47","47 Ω"],["100","100 Ω"],["150","150 Ω"],["220","220 Ω"],["330","330 Ω"],["470","470 Ω"],["1000","1 kΩ"]],"220")],
 js=r"""
function update(){var vs=v("vs"),vf=parseFloat(sv("color")),target=v("target"),r=parseFloat(sv("r"));
 var rNeed=(vs-vf)/(target/1000),iAct=vs>vf?(vs-vf)/r*1000:0,pR=Math.pow(iAct/1000,2)*r,bright=Math.min(1.4,iAct/20);
 clear();line(120,180,300,180,"#2b2622",3);rect(300,164,90,32,"#f6ecdd","#8a5a33");txt(r+" Ω",345,186,"#2b2622","center");
 line(390,180,470,180,"#2b2622",3);
 var glow=iAct<=0?0:Math.min(1,iAct/25);
 circ(520,180,26+glow*44,"rgba(255,180,60,"+(0.15+glow*0.55)+")");
 ctx.beginPath();ctx.moveTo(500,158);ctx.lineTo(500,202);ctx.lineTo(540,180);ctx.closePath();
 ctx.fillStyle=iAct>35?"#5a3a2a":(glow>0.05?"#ffb43c":"#cccccc");ctx.fill();ctx.strokeStyle="#2b2622";ctx.stroke();
 line(540,156,540,204,"#2b2622",4);line(540,180,630,180,"#2b2622",3);
 txt("電源 "+vs+" V",120,150);txt("LED Vf="+vf+" V",470,120);
 if(iAct>35)txt("冒煙了！",520,96,"#b23a2a","center",18);
 metrics([["需要的電阻 (Vs−Vf)/I",rNeed>0?fmt(rNeed,0)+" Ω":"電壓不足"],
  ["實際電流",fmt(iAct,1)+" mA"],["電阻耗散功率",fmt(pR*1000,0)+" mW"],["相對亮度（20mA=1）",fmt(bright,2)]]);
 verdict(vs<=vf?"電源電壓低於 LED 順向電壓，LED 不會亮——藍白光 LED 接 3V 常常就是這樣。":
  iAct>30?"電流 "+fmt(iAct,0)+" mA 超過一般 LED 上限 30 mA，會快速衰減甚至燒毀，換大一點的電阻。":
  iAct<3?"電流太小，幾乎看不到亮，換小一點的電阻。":"電流在安全範圍，亮度與壽命平衡得不錯。",vs<=vf||iAct>30?"bad":iAct<3?"warn":"");
}
""")

lab(slug="series-parallel",cat="circuit",title="串聯並聯：一顆壞掉會怎樣",
 goal="比較串聯、並聯、混聯時每顆燈泡的電壓、功率與故障影響。",
 mis="串並聯只是接法不同，亮度應該一樣。",q="聖誕燈串一顆壞整串滅，是哪種接法？為什麼現在不這樣做了？",time="20 分鐘",
 mat="小燈泡座、電池盒、電線、開關",safe="燈泡會發燙，通電時不要摸玻璃；短路會讓電線發熱。",
 close="接法決定電壓怎麼分、電流怎麼分，也決定故障怎麼擴散。",
 hint="換接法與燈泡數，模擬一顆燒斷，看其他燈泡亮度與總電流。",
 controls=[S("topo","接法",[["series","全部串聯"],["parallel","全部並聯"],["mixed","兩串並聯（混聯）"]]),
  R("n","燈泡數量",2,6,1,4," 顆"),R("vs","電源電壓",3,12,1,6," V"),R("rb","每顆燈泡電阻",10,60,5,30," Ω"),
  S("broken","故障模擬",[["0","全部正常"],["1","第 1 顆燒斷（斷路）"]])],
 js=r"""
function update(){var topo=sv("topo"),n=v("n"),vs=v("vs"),rb=v("rb"),broken=sv("broken")==="1";
 var perV=[],totalI=0;
 if(topo==="series"){var alive=broken?0:n;for(var i=0;i<n;i++)perV.push(broken?0:vs/n);totalI=broken?0:vs/(n*rb)}
 else if(topo==="parallel"){for(var j=0;j<n;j++)perV.push(broken&&j===0?0:vs);totalI=vs/rb*(n-(broken?1:0))}
 else{var half=Math.ceil(n/2),half2=n-half;var deadBranch=broken;
  for(var k=0;k<n;k++){if(k<half)perV.push(deadBranch?0:vs/half);else perV.push(half2?vs/half2:0)}
  totalI=(deadBranch?0:vs/(half*rb))+(half2?vs/(half2*rb):0)}
 clear();txt(topo==="series"?"串聯：電壓平分，一顆斷全滅":topo==="parallel"?"並聯：每顆都吃滿電壓":"混聯：兩串各自獨立",360,42,"#2b2622","center",16);
 perV.forEach(function(pv,i){var x=110+i*(520/Math.max(1,n-1||1));if(n===1)x=360;var pw=pv*pv/rb,glow=Math.min(1,pw/1.2);
  circ(x,180,24+glow*30,"rgba(255,180,60,"+(glow*0.6)+")");circ(x,180,22,pv>0?"#ffcf6e":"#dddddd","#8a5a33");
  txt(fmt(pv,1)+"V",x,238,"#2b2622","center");txt(fmt(pw,2)+"W",x,262,"#6f6259","center",13);
  if(broken&&((topo!=="mixed"&&i===0)||(topo==="mixed"&&i===0)))txt("✕ 燒斷",x,120,"#b23a2a","center")});
 var totalP=perV.reduce(function(s,pv){return s+pv*pv/rb},0);
 metrics([["總電流",fmt(totalI*1000,0)+" mA"],["總功率",fmt(totalP,2)+" W"],
  ["最亮燈泡功率",fmt(Math.max.apply(null,perV.map(function(pv){return pv*pv/rb})),2)+" W"],
  ["還亮著的燈泡",perV.filter(function(pv){return pv>0}).length+" / "+n+" 顆"]]);
 verdict(topo==="series"&&broken?"串聯一顆斷路，整串全滅——這就是老式聖誕燈的惡夢。":
  topo==="parallel"?"並聯每顆獨立，壞一顆其他照亮；代價是總電流大、電線要夠粗。":
  topo==="series"?"串聯電壓被平分，每顆只分到 "+fmt(vs/n,1)+" V，所以變暗。":"混聯是折衷：故障只影響其中一串。",topo==="series"&&broken?"bad":"");
}
""")

lab(slug="voltage-divider-sensor",cat="circuit",title="分壓與感測器：把世界變電壓",
 goal="用分壓電路把光／溫度變化轉成可讀的電壓與 ADC 數值。",
 mis="感測器直接輸出「亮度」或「溫度」這種數字。",q="為什麼光敏電阻要串一顆固定電阻，微控制器才讀得到？",time="25 分鐘",
 mat="光敏電阻或熱敏電阻、10kΩ 電阻、Arduino／micro:bit、麵包板",safe="接線前斷電；確認電源 3.3V/5V 不要接錯。",
 close="感測器先把物理量變電阻，分壓再把電阻變電壓，ADC 最後變數字。",
 hint="選感測器、調環境刺激與固定電阻，看感測電阻、分壓輸出與 ADC 讀值。",
 controls=[S("sensor","感測器",[["ldr","光敏電阻（照度）"],["ntc","熱敏電阻 NTC（溫度）"]]),
  R("stim","環境刺激（lux 或 °C）",0,1000,10,300,""),R("rf","固定電阻",1,100,1,10," kΩ"),S("vcc","電源電壓",[["5","5 V"],["3.3","3.3 V"]])],
 js=r"""
function update(){var sensor=sv("sensor"),stim=v("stim"),rf=v("rf")*1000,vcc=parseFloat(sv("vcc"));var rs,note;
 if(sensor==="ldr"){var lux=Math.max(1,stim);rs=50000*Math.pow(100/lux,0.7);note="照度 "+fmt(lux,0)+" lux"}
 else{var temp=Math.min(80,stim/12.5);var tk=temp+273.15;rs=10000*Math.exp(3950*(1/tk-1/298.15));note="溫度約 "+fmt(temp,0)+" °C（滑桿/12.5）"}
 var vout=vcc*rf/(rs+rf),adc=Math.round(vout/vcc*1023),sens=Math.abs(vcc*rf/(rs*0.9+rf)-vout)*1000;
 clear();line(200,60,200,120,"#2b2622",3);txt("Vcc "+vcc+"V",140,52);
 rect(172,120,56,80,"#f6ecdd","#c75b26");txt(sensor==="ldr"?"光敏":"熱敏",200,166,"#c75b26","center");
 line(200,200,200,230,"#2b2622",3);circ(200,230,6,"#b23a2a");line(206,230,420,230,"#b23a2a",3);
 txt("Vout = "+fmt(vout,2)+" V → ADC "+adc,430,238,"#b23a2a");
 line(200,230,200,260,"#2b2622",3);rect(172,260,56,60,"#e9f2e4","#3f7d5a");txt("固定",200,296,"#3f7d5a","center");
 line(200,320,200,340,"#2b2622",3);txt("GND",178,356);txt(note,470,120,"#2f6f8f");
 metrics([["感測器電阻",fmt(rs/1000,1)+" kΩ"],["輸出電壓 Vout",fmt(vout,2)+" V"],
  ["ADC 讀值（10-bit）",adc+" / 1023"],["靈敏度（刺激變化 10%）","約 "+fmt(sens,0)+" mV"]]);
 verdict(vout<vcc*0.08||vout>vcc*0.92?"Vout 已經貼近電源或地，解析度浪費掉了——換一顆接近感測器電阻的固定電阻。":
  "固定電阻與感測器電阻同數量級時，分壓最靈敏。",vout<vcc*0.08||vout>vcc*0.92?"warn":"");
}
""")

lab(slug="pwm-dimming",cat="circuit",title="PWM 調光調速：用開關騙眼睛",
 goal="理解 duty cycle 如何控制平均電壓、亮度與馬達轉速。",
 mis="調光就是把電壓調小，跟水龍頭一樣。",q="PWM 調暗的 LED，用手機慢動作拍會看到什麼？",time="20 分鐘",
 mat="Arduino／micro:bit、LED、直流馬達、手機慢動作攝影",safe="馬達不要直接接微控制器腳位，要用驅動板；注意電源極性。",
 close="PWM 不調電壓大小，它調「開的時間比例」，平均效果才是你要的。",
 hint="調 duty cycle 與頻率，看波形、平均電壓、閃爍感與馬達轉速。",
 controls=[R("duty","Duty cycle",0,100,1,50," %"),R("freq","PWM 頻率",10,5000,10,490," Hz"),R("vs","電源電壓",3,12,0.5,5," V"),
  S("load","負載",[["led","LED 調光"],["motor","直流馬達調速"]])],
 js=r"""
function update(){var duty=v("duty"),freq=v("freq"),vs=v("vs"),load=sv("load");
 var vavg=vs*duty/100,vrms=vs*Math.sqrt(duty/100),rpm=6000*duty/100*(vs/5);
 clear();var Lx=70,Rx=680,T=60,B=260,periods=4,pw=(Rx-Lx)/periods;
 line(Lx,B,Rx,B,"#8a5a33",2);ctx.strokeStyle="#c75b26";ctx.lineWidth=3;ctx.beginPath();
 for(var p=0;p<periods;p++){var x=Lx+p*pw,on=pw*duty/100;
  ctx.moveTo(x,B);ctx.lineTo(x,T);ctx.lineTo(x+on,T);ctx.lineTo(x+on,B);ctx.lineTo(x+pw,B)}ctx.stroke();
 ctx.setLineDash([6,5]);line(Lx,B-(B-T)*duty/100,Rx,B-(B-T)*duty/100,"#3f7d5a",2.5);ctx.setLineDash([]);
 txt("平均電壓 "+fmt(vavg,2)+" V",Rx-170,B-(B-T)*duty/100-10,"#3f7d5a");
 txt(vs+" V",Lx-8,T+5,"#6f6259","right");txt("0 V",Lx-8,B,"#6f6259","right");
 txt("一週期 = "+fmt(1000/freq,2)+" ms，開 "+fmt(10*duty/freq,2)+" ms",360,320,"#2b2622","center");
 metrics([["平均電壓",fmt(vavg,2)+" V"],["RMS 電壓（發熱相關）",fmt(vrms,2)+" V"],
  [load==="led"?"感知亮度約":"馬達轉速約",load==="led"?fmt(Math.pow(duty/100,0.6)*100,0)+" %":fmt(rpm,0)+" rpm"],
  ["閃爍風險",freq<60?"明顯閃爍":freq<200?"餘光可能察覺":"幾乎無感"]]);
 verdict(freq<60?"頻率太低，眼睛直接看到閃爍，馬達也會抖——提高頻率（Arduino 預設約 490Hz）。":
  load==="motor"&&duty>0&&duty<18?"duty 太小，馬達扭力不足以克服靜摩擦，會嗡嗡叫不轉。":
  "duty 決定平均效果，頻率決定騙不騙得過眼睛與馬達慣性。",freq<60?"warn":(load==="motor"&&duty>0&&duty<18)?"warn":"");
}
""")

lab(slug="battery-runtime",cat="circuit",title="電池容量與續航：mAh 不是全部",
 goal="用 Wh 算續航，並把電池重量一起納入選型。",
 mis="mAh 越大越好，買最大顆就對了。",q="3.7V 10000mAh 和 12V 3000mAh，哪顆能量比較多？",time="20 分鐘",
 mat="行動電源、USB 電流計、秤、各種電池標籤照片",safe="鋰電池不要刺穿、不要短路；膨脹的電池立刻停用並回收。",
 close="比電池要比 Wh 與重量，mAh 單獨看會騙人。",
 hint="選電池化學與電壓、調容量與負載功率，看續航、重量與放電倍率。",
 controls=[R("mah","容量",500,20000,100,5000," mAh"),S("volt","電池電壓",[["3.7","3.7 V（單顆鋰電）"],["7.4","7.4 V（2S 鋰電）"],["12","12 V（鉛酸／3S）"]]),
  R("load","負載功率",0.5,50,0.5,5," W"),S("chem","電池種類",[["200","鋰離子（200 Wh/kg）"],["80","鎳氫（80 Wh/kg）"],["35","鉛酸（35 Wh/kg）"]])],
 js=r"""
function update(){var mah=v("mah"),volt=parseFloat(sv("volt")),load=v("load"),dens=parseFloat(sv("chem"));
 var wh=mah/1000*volt,usable=wh*0.85,runtime=usable/load,weight=wh/dens*1000,current=load/volt,crate=current/(mah/1000);
 bars([["總能量 Wh",wh,"#c75b26"],["可用能量 Wh",usable,"#b8860b"],["續航 h",runtime,"#3f7d5a"],["重量 g/10",weight/10,"#2f6f8f"]],
  Math.max(wh,runtime,weight/10,1));
 txt("（重量柱為 g÷10，方便同圖比較）",360,30,"#6f6259","center",13);
 metrics([["總能量",fmt(wh,1)+" Wh"],["可用續航（85% 效率）",fmt(runtime,1)+" 小時"],
  ["電池重量約",fmt(weight,0)+" g"],["放電電流 / 倍率",fmt(current,2)+" A / "+fmt(crate,2)+"C"]]);
 verdict(crate>2?"放電倍率 "+fmt(crate,1)+"C 太高，電池會發熱、壽命縮短，甚至保護板跳脫。":
  weight>800?"續航夠但重量 "+fmt(weight,0)+" g，帶著走的產品要認真考慮——能量密度才是關鍵。":
  "用 Wh 比較不同電壓的電池才公平，續航 = 可用 Wh ÷ 負載 W。",crate>2?"bad":weight>800?"warn":"");
}
""")

lab(slug="short-circuit-protection",cat="circuit",title="短路與保護診斷：保險絲救全家",
 goal="診斷短路電流、電線壓降與發熱，選對保險絲。",
 mis="電線粗細隨便選，有電通就好。",q="保險絲燒了換大一號的，為什麼是危險動作？",time="25 分鐘",
 mat="三用電表、保險絲座、不同線徑電線（斷電量測）",safe="本 lab 只模擬；真實短路不要故意製造。量測前確認斷電。",
 close="保險絲是故意設計的最弱環節，它先死，電線才不會燒。",
 hint="選線徑、長度、負載與保險絲，切換正常／短路，看電流與發熱。",
 controls=[S("awg","電線線徑",[["24","24 AWG（細）"],["20","20 AWG"],["16","16 AWG"],["12","12 AWG（粗）"]],"20"),
  R("len","電線長度（來回）",0.5,10,0.5,2," m"),R("load","正常負載電流",0.5,20,0.5,3," A"),
  S("fuse","保險絲額定",[["1","1 A"],["3","3 A"],["5","5 A"],["10","10 A"],["20","20 A"]],"5"),
  S("fault","電路狀態",[["ok","正常運作"],["short","發生短路（負載被短接）"]])],
 js=r"""
function update(){var awg=sv("awg"),len=v("len"),load=v("load"),fuse=parseFloat(sv("fuse")),fault=sv("fault");
 var spec={"24":[0.084,3.5],"20":[0.033,7],"16":[0.013,13],"12":[0.0052,25]}[awg]; // Ω/m, 安全電流A
 var rWire=spec[0]*len,vs=12;
 var current=fault==="short"?vs/(rWire+0.05):load;
 var drop=current*rWire,heat=current*current*rWire,trip=current>fuse;
 var wireSafe=current<=spec[1];
 clear();line(90,180,630,180,trip?"#cccccc":(heat>20?"#b23a2a":"#c75b26"),4+ (24-parseInt(awg))/3);
 rect(90,140,90,80,"#2b2622");txt("12V 電源",135,186,"#fff","center",14);
 rect(300,158,80,44,trip?"#fbe3dd":"#e9f2e4",trip?"#b23a2a":"#3f7d5a");
 txt(trip?"保險絲熔斷":"保險絲 "+fuse+"A",340,186,trip?"#b23a2a":"#3f7d5a","center",14);
 rect(520,140,110,80,fault==="short"?"#b23a2a":"#2f6f8f");txt(fault==="short"?"短路點！":"負載",575,186,"#fff","center",15);
 txt("電流 "+fmt(current,1)+" A",360,110,current>spec[1]?"#b23a2a":"#2b2622","center",18);
 if(heat>20&&!trip)txt("電線正在發熱冒煙…",360,270,"#b23a2a","center",17);
 metrics([["電線電阻",fmt(rWire,3)+" Ω"],["實際電流",fmt(current,1)+" A"],
  ["電壓降",fmt(drop,2)+" V"],["電線發熱功率",fmt(heat,1)+" W"],["電線安全電流",spec[1]+" A"]]);
 verdict(fault==="short"&&trip?"短路電流 "+fmt(current,0)+" A 讓保險絲熔斷，電路被切斷——這正是它存在的目的。":
  fault==="short"&&!trip?"危險！保險絲額定比短路電流還大（或電線太細先燒），保護失效。":
  !wireSafe?"正常電流就超過電線安全值，電線會長期發熱，換粗線或降負載。":
  drop>1?"壓降 "+fmt(drop,1)+" V 太大，負載端電壓不足——線太細或太長。":"電流、壓降、保險絲都在合理範圍。 ",
  (fault==="short"&&!trip)||!wireSafe?"bad":drop>1?"warn":"");
}
""")

# ---------- C 感測與控制 ----------
lab(slug="ultrasonic-blind-zone",cat="control",title="超音波距離與盲區：量不到的地方",
 goal="理解 HC-SR04 的盲區、波束角與溫度對測距的影響。",
 mis="感測器什麼都量得到，數字出來就是真的。",q="障礙物貼太近時，超音波為什麼反而讀不到？",time="20 分鐘",
 mat="HC-SR04、Arduino、捲尺、紙板障礙物",safe="接線斷電操作；模組邊角較利，小心拿取。",
 close="每顆感測器都有盲區與條件，讀值前先問它量不量得到。",
 hint="移動障礙物距離、角度與大小，調氣溫，看回波時間與量測結果。",
 controls=[R("dist","障礙物距離",1,450,1,80," cm"),R("angle","偏離正前方角度",0,40,1,5,"°"),
  R("size","障礙物寬度",2,60,1,20," cm"),R("temp","氣溫",0,40,1,25," °C")],
 js=r"""
function update(){var dist=v("dist"),ang=v("angle"),size=v("size"),temp=v("temp");
 var c=331.3+0.606*temp,echoUs=2*(dist/100)/c*1e6;
 var beamHalf=7.5,footprint=2*dist*Math.tan(beamHalf*Math.PI/180);
 var inBeam=ang<=beamHalf+Math.atan((size/2)/dist)*180/Math.PI;
 var status=dist<2?"盲區（<2cm）":dist>400?"超出量程（>400cm）":!inBeam?"不在波束內":size<footprint*0.25?"回波太弱，不穩定":"量測成功";
 var measured=status==="量測成功"||status.indexOf("不穩定")>=0?dist*(331.3+0.606*temp)/(331.3+0.606*20):null;
 clear();var sx=110,sy=185,sc=520/450;
 ctx.fillStyle="rgba(199,91,38,.16)";ctx.beginPath();ctx.moveTo(sx,sy);
 ctx.lineTo(sx+400*sc,sy-Math.tan(beamHalf*Math.PI/180)*400*sc);ctx.lineTo(sx+400*sc,sy+Math.tan(beamHalf*Math.PI/180)*400*sc);
 ctx.closePath();ctx.fill();txt("波束 ±7.5°",sx+330,sy-58,"#c75b26");
 rect(sx-34,sy-26,34,52,"#2b2622");circ(sx-17,sy-12,8,"#f0c9a6");circ(sx-17,sy+12,8,"#f0c9a6");
 txt("HC-SR04",sx-17,sy+48,"#2b2622","center",13);
 var ox=sx+dist*sc,oy=sy-Math.tan(ang*Math.PI/180)*dist*sc*0.6;
 rect(ox,oy-size*sc*0.7,12,size*sc*1.4,status==="量測成功"?"#3f7d5a":"#b23a2a");
 txt("障礙物",ox+6,oy-size*sc*0.7-10,"#2b2622","center",13);
 line(sx,sy,Math.min(ox,690),oy,"#2f6f8f",1.5);
 metrics([["聲速（依氣溫）",fmt(c,1)+" m/s"],["回波時間",fmt(echoUs,0)+" µs"],
  ["狀態",status],["若程式假設 20°C 讀值",measured?fmt(measured,1)+" cm":"無讀值"]]);
 verdict(status==="量測成功"?"量得到。注意氣溫差 10°C，讀值誤差約 "+fmt(Math.abs(dist*0.606*10/c),1)+" cm，精密場合要補償。":
  status.indexOf("盲區")>=0?"太近了：發射還沒結束回波就回來，模組分不出來，這就是盲區。":
  status.indexOf("波束")>=0?"障礙物不在波束錐內，感測器「看」不到它，讀值會跳到更遠的東西或無回波。":
  status,"warn");
}
""")

lab(slug="threshold-hysteresis",cat="control",title="門檻與遲滯：消除開關抖動",
 goal="用雙門檻（遲滯）消除感測值在門檻附近抖動造成的開關亂跳。",
 mis="一個門檻就夠，超過開、以下關，很合理。",q="黃昏時路燈為什麼不會一直閃？它用了什麼招？",time="25 分鐘",
 mat="光敏電阻、Arduino、LED 或繼電器模組",safe="繼電器接市電負載需教師監督；課堂先用 LED 代替燈泡。",
 close="門檻決定何時動作，遲滯決定動作後多穩。",
 hint="調門檻、遲滯寬度與雜訊，看單門檻與雙門檻的開關次數對照。",
 controls=[R("th","門檻（照度）",100,900,10,500," lux"),R("hyst","遲滯寬度",0,300,10,120," lux"),R("noise","雜訊幅度",0,200,5,80," lux")],
 js=r"""
function update(){var th=v("th"),hyst=v("hyst"),noise=v("noise");var rnd=seeded(42);
 var lux=[],single=[],dual=[],sState=0,dState=0,sCount=0,dCount=0;
 for(var i=0;i<200;i++){var base=th+260*Math.sin(i/200*2*Math.PI*2);var val=base+(rnd()-0.5)*2*noise;lux.push(val);
  var ns=val<th?1:0;if(ns!==sState&&i>0)sCount++;sState=ns;single.push(ns);
  var nd=dState;if(val<th-hyst/2)nd=1;else if(val>th+hyst/2)nd=0;if(nd!==dState&&i>0)dCount++;dState=nd;dual.push(nd)}
 plot([[lux,"#b8860b","照度 lux"]],th-450,th+450,"照度隨時間（模擬黃昏波動）");
 // overlay states at bottom
 function stateLine(arr,y,color,label){ctx.strokeStyle=color;ctx.lineWidth=2.5;ctx.beginPath();
  arr.forEach(function(p,i){var x=64+(695-64)*i/(arr.length-1),yy=y-p*16;i?ctx.lineTo(x,yy):ctx.moveTo(x,yy)});ctx.stroke();txt(label,66,y+16,color,"left",13)}
 stateLine(single,300,"#b23a2a","單門檻開關");stateLine(dual,336,"#3f7d5a","雙門檻（遲滯）開關");
 metrics([["單門檻切換次數",sCount+" 次"],["雙門檻切換次數",dCount+" 次"],
  ["開燈門檻","低於 "+fmt(th-hyst/2,0)+" lux"],["關燈門檻","高於 "+fmt(th+hyst/2,0)+" lux"]]);
 verdict(hyst===0?"遲滯 0 等於單門檻，雜訊一跨線就切換，繼電器會喀喀喀跳個不停。":
  dCount<sCount?"遲滯把切換從 "+sCount+" 次降到 "+dCount+" 次——中間地帶「維持現狀」就是穩定來源。":
  "遲滯太寬會變遲鈍：天都亮了還不關燈，要在穩定與靈敏間取捨。",hyst===0?"warn":"");
}
""")

lab(slug="pid-control",cat="control",title="PID 入門：調參不是玄學",
 goal="親手調 P/I/D，看溫度控制曲線的上升、震盪與穩態誤差。",
 mis="PID 調參是玄學，靠運氣轉旋鈕。",q="只有 P 的時候，為什麼溫度永遠差目標一點點？",time="35 分鐘",
 mat="Arduino、溫度感測器、小加熱片或風扇（低壓）",safe="加熱元件會燙，教師監督下操作；先用風扇＋燈泡模擬更安全。",
 close="P 管力道、I 管補差、D 管煞車，三者分工明確。",
 hint="調 Kp、Ki、Kd 與目標溫度，模擬 120 秒加熱迴圈，看震盪與誤差。",
 controls=[R("kp","Kp（比例）",0,8,0.1,2.5,""),R("ki","Ki（積分）",0,1,0.02,0.12,""),R("kd","Kd（微分）",0,3,0.1,0.4,""),
  R("sp","目標溫度",40,90,1,65," °C")],
 js=r"""
function update(){var kp=v("kp"),ki=v("ki"),kd=v("kd"),sp=v("sp");
 var T=25,integ=0,prevErr=sp-T,pts=[],maxT=25,dt=0.5,ambient=25;
 for(var i=0;i<240;i++){var err=sp-T;integ+=err*dt;integ=Math.max(-300,Math.min(300,integ));
  var deriv=(err-prevErr)/dt;prevErr=err;
  var u=kp*err+ki*integ+kd*deriv;u=Math.max(0,Math.min(100,u)); // 加熱功率 %
  T+=(u*0.055-(T-ambient)*0.02)*dt*2;pts.push(T);maxT=Math.max(maxT,T)}
 var finalErr=sp-pts[pts.length-1],over=Math.max(0,maxT-sp);
 var settle="未穩定";for(var j=0;j<pts.length;j++){var ok=true;for(var k=j;k<pts.length;k++)if(Math.abs(pts[k]-sp)>2){ok=false;break}
  if(ok){settle=fmt(j*dt,0)+" 秒";break}}
 plot([[pts,"#c75b26","溫度 °C"]],20,Math.max(95,sp+18),"溫度（120 秒模擬）");
 var ySp=316-(316-34)*(sp-20)/(Math.max(95,sp+18)-20);
 ctx.setLineDash([6,5]);line(64,ySp,695,ySp,"#3f7d5a",2);ctx.setLineDash([]);txt("目標 "+sp+"°C",600,ySp-8,"#3f7d5a");
 metrics([["超調量",fmt(over,1)+" °C"],["最終誤差",fmt(finalErr,1)+" °C"],
  ["進入 ±2°C 時間",settle],["最高溫度",fmt(maxT,1)+" °C"]]);
 verdict(over>8?"超調 "+fmt(over,0)+"°C 太大：Kp 太猛或 Kd 太小，接近目標時沒煞車。":
  Math.abs(finalErr)>3&&ki===0?"穩態誤差 "+fmt(finalErr,1)+"°C 消不掉——這正是積分項 Ki 存在的理由。":
  Math.abs(finalErr)<=1&&over<=3?"調得不錯：快、穩、不超調。記下這組參數，它只適用這個系統。":
  "再微調：先 P 到微震盪，加 D 壓震盪，最後 I 消誤差。",over>8?"warn":"");
}
""")

lab(slug="servo-angle",cat="control",title="伺服馬達角度：脈寬與扭力",
 goal="把 PWM 脈寬對應到角度，並檢查負載扭力夠不夠。",
 mis="伺服想轉幾度就幾度，扭力不用管。",q="手臂伸長兩倍，同樣重量為什麼伺服就撐不住？",time="20 分鐘",
 mat="SG90 或 MG996R 伺服、Arduino、冰棒棍手臂、砝碼",safe="伺服堵轉會發熱耗電，發現卡住立刻斷電。",
 close="角度由脈寬決定，能不能撐住由扭力決定。",
 hint="調脈寬、負載與臂長，換伺服型號，看角度與扭力餘裕。",
 controls=[R("pulse","控制脈寬",400,2600,10,1500," µs"),R("load","臂端負載",10,1000,10,200," g"),
  R("arm","手臂長度",2,20,0.5,8," cm"),S("model","伺服型號",[["1.8","SG90（1.8 kg·cm）"],["9.4","MG996R（9.4 kg·cm）"],["20","DS3218（20 kg·cm）"]])],
 js=r"""
function update(){var pulse=v("pulse"),load=v("load"),arm=v("arm"),rated=parseFloat(sv("model"));
 var angle=Math.max(0,Math.min(180,(pulse-500)/2000*180));
 var need=load/1000*arm,margin=rated/need,stallCurrent=0.2+need/rated*1.8;
 clear();var cx=300,cy=260;rect(cx-70,cy-30,140,60,"#2b2622");txt("伺服",cx,cy+6,"#fff","center");
 var th=(180-angle)*Math.PI/180,len=arm*13;
 line(cx,cy-30,cx+Math.cos(th)*len,cy-30-Math.sin(th)*len,margin<1?"#b23a2a":"#c75b26",9);
 circ(cx+Math.cos(th)*len,cy-30-Math.sin(th)*len,16,margin<1?"#b23a2a":"#3f7d5a");
 txt(load+" g",cx+Math.cos(th)*len,cy-58-Math.sin(th)*len,"#2b2622","center");
 ctx.strokeStyle="#b8860b";ctx.setLineDash([4,4]);ctx.beginPath();ctx.arc(cx,cy-30,len,Math.PI,0);ctx.stroke();ctx.setLineDash([]);
 txt("角度 "+fmt(angle,0)+"°",cx,80,"#c75b26","center",20);
 if(pulse<500||pulse>2500)txt("脈寬超出 500–2500µs，角度被夾住，硬轉會傷齒輪",360,330,"#b23a2a","center");
 metrics([["對應角度",fmt(angle,0)+"°"],["需要扭力",fmt(need,2)+" kg·cm"],
  ["額定扭力",rated+" kg·cm"],["扭力餘裕",fmt(margin,2)+" 倍"],["估計電流",fmt(stallCurrent,1)+" A"]]);
 verdict(margin<1?"扭力不足：需要 "+fmt(need,1)+" kg·cm，伺服只有 "+rated+"，會堵轉發熱。縮短手臂或換大伺服。":
  margin<1.5?"勉強夠，但餘裕小，動作加速時可能抖動或掉角度。":
  "扭力餘裕健康。記住扭力 = 重量 × 臂長，臂長是最便宜的調整旋鈕。",margin<1?"bad":margin<1.5?"warn":"");
}
""")

lab(slug="h-bridge-motor",cat="control",title="H 橋與馬達方向：四個開關的邏輯",
 goal="用 IN1/IN2 與 PWM 理解馬達正轉、反轉、煞車與滑行。",
 mis="馬達反接就好，方向控制不用電路。",q="煞車和滑行差在哪？下坡小車該用哪個？",time="25 分鐘",
 mat="L298N 或 TB6612 驅動板、直流馬達、電池",safe="馬達電源與邏輯電源分開供電並共地；不要帶電改線。",
 close="H 橋用四個開關決定電流方向，程式才能控制正反轉。",
 hint="切換 IN1、IN2、PWM 與電壓，看馬達狀態、轉速與電流。",
 controls=[S("in1","IN1",[["1","HIGH（1）"],["0","LOW（0）"]]),S("in2","IN2",[["0","LOW（0）"],["1","HIGH（1）"]]),
  R("duty","ENA PWM duty",0,100,1,70," %"),R("vs","馬達電源",3,12,0.5,7.4," V")],
 js=r"""
function update(){var in1=sv("in1"),in2=sv("in2"),duty=v("duty"),vs=v("vs");
 var state,rpm,current;
 if(in1==="1"&&in2==="0"){state="正轉";rpm=180*vs/7.4*duty/100;current=0.15+duty/100*0.85}
 else if(in1==="0"&&in2==="1"){state="反轉";rpm=-180*vs/7.4*duty/100;current=0.15+duty/100*0.85}
 else if(in1==="1"&&in2==="1"){state="煞車（兩端接高）";rpm=0;current=0.4}
 else{state="滑行（兩端接低）";rpm=0;current=0.02}
 clear();var x1=200,x2=520,yT=70,yB=270;
 txt("Vcc "+vs+"V",360,44,"#b23a2a","center",16);line(x1,yT,x2,yT,"#b23a2a",3);line(x1,yB,x2,yB,"#2b2622",3);txt("GND",360,yB+28,"#2b2622","center");
 function sw(x,y,on,label){rect(x-42,y-20,84,40,on?"#3f7d5a":"#e8ded0",on?"#3f7d5a":"#8a5a33");txt(label,x,y+6,on?"#fff":"#6f6259","center",14)}
 var s1=in1==="1",s2=in2==="1";
 sw(x1,120,s1,"Q1 "+(s1?"ON":"OFF"));sw(x1,220,!s1,"Q2 "+(!s1?"ON":"OFF"));
 sw(x2,120,s2,"Q3 "+(s2?"ON":"OFF"));sw(x2,220,!s2,"Q4 "+(!s2?"ON":"OFF"));
 line(x1,140,x1,200,"#2b2622",2);line(x2,140,x2,200,"#2b2622",2);
 circ(360,170,42,"#f6ecdd","#c75b26");txt("M",360,178,"#c75b26","center",22);
 line(x1,170,318,170,state==="正轉"?"#3f7d5a":"#999999",3);line(402,170,x2,170,state==="反轉"?"#3f7d5a":"#999999",3);
 txt(state==="正轉"?"電流 →→→":state==="反轉"?"←←← 電流":state,360,320,state.indexOf("轉")>=0?"#3f7d5a":"#b8860b","center",17);
 metrics([["馬達狀態",state],["轉速約",fmt(rpm,0)+" rpm"],["電流約",fmt(current,2)+" A"],["功率約",fmt(vs*current,1)+" W"]]);
 verdict(state.indexOf("煞車")>=0?"煞車：馬達兩端短接，發電機效應快速停下，適合精準定位。":
  state.indexOf("滑行")>=0?"滑行：斷電靠慣性慢慢停，省電但停不準。":
  "IN1/IN2 決定方向，PWM duty 決定速度——兩個維度分開控制。","");
}
""")

lab(slug="open-vs-closed-loop",cat="control",title="開迴路 vs 閉迴路：擾動下見真章",
 goal="在擾動下比較開迴路與閉迴路的速度控制誤差。",
 mis="有感測器就自動準確，裝上就好。",q="閉迴路為什麼還需要調增益？增益太大會怎樣？",time="25 分鐘",
 mat="直流馬達、編碼器或霍爾感測、Arduino",safe="旋轉部件加護罩；手指遠離轉軸。",
 close="開迴路靠猜，閉迴路靠量；量了還要會修正才算控制。",
 hint="調目標轉速、擾動（上坡／載重）與閉迴路增益，看兩條曲線分岔。",
 controls=[R("target","目標轉速",50,300,10,180," rpm"),R("disturb","擾動強度（載重/坡度）",0,60,1,30," %"),
  R("gain","閉迴路修正增益",0,3,0.1,1.2,"")],
 js=r"""
function update(){var target=v("target"),dist=v("disturb")/100,gain=v("gain");
 var open=[],closed=[],so=0,sc=0,pwmO=target/300*100,pwmC=pwmO;
 for(var i=0;i<160;i++){var d=i<60?0:dist; // 第 60 步起加擾動
  var goalO=pwmO/100*300*(1-d);so+=(goalO-so)*0.08;open.push(so);
  var err=target-sc;pwmC=Math.max(0,Math.min(100,pwmO+gain*err*0.35));
  var goalC=pwmC/100*300*(1-d);sc+=(goalC-sc)*0.08;closed.push(sc)}
 plot([[open,"#b23a2a","開迴路"],[closed,"#3f7d5a","閉迴路"]],0,target*1.35,"轉速 rpm（中段加入擾動）");
 var errO=target-open[159],errC=target-closed[159];
 var osc=0;for(var j=120;j<159;j++)if((closed[j]-target)*(closed[j+1]-target)<0)osc++;
 metrics([["開迴路最終誤差",fmt(errO,0)+" rpm"],["閉迴路最終誤差",fmt(errC,0)+" rpm"],
  ["閉迴路最終 PWM",fmt(pwmC,0)+" %"],["閉迴路尾段震盪穿越",osc+" 次"]]);
 verdict(gain===0?"增益 0 的閉迴路等於開迴路——有感測器但不用它修正，裝飾而已。":
  osc>6?"增益太大，修正過頭來回震盪，這就是控制系統的經典翻車。":
  Math.abs(errC)<Math.abs(errO)*0.4?"擾動一來開迴路直接掉速，閉迴路自己加 PWM 補回來。":
  "增益偏小，補償不夠力，誤差還在。",gain===0||osc>6?"warn":"");
}
""")

# ---------- D 設計與製造 ----------
lab(slug="tolerance-fit",cat="make",title="公差與配合：太緊太鬆都不行",
 goal="用軸孔尺寸差判斷間隙配合、過渡配合與干涉配合。",
 mis="尺寸寫多少就做多少，10mm 軸配 10mm 孔剛剛好。",q="為什麼軸和孔都寫 10mm，實際上裝不進去？",time="25 分鐘",
 mat="游標卡尺、不同尺寸的軸與軸承、3D 列印測試件",safe="壓配不要用蠻力敲，損壞零件也傷手。",
 close="設計尺寸要留公差，配合是刻意設計的鬆緊。",
 hint="拖軸徑與孔徑，看間隙、配合種類、裝配力道與晃動量。",
 controls=[R("hole","孔徑",9.80,10.30,0.01,10.05," mm"),R("shaft","軸徑",9.70,10.20,0.01,9.98," mm"),
  S("use","用途",[["rotate","要轉動（軸承座）"],["locate","定位（可拆）"],["press","壓配（不拆）"]])],
 js=r"""
function update(){var hole=v("hole"),shaft=v("shaft"),use=sv("use");var gap=(hole-shaft)*1000; // µm
 var type=gap>25?"間隙配合（鬆）":gap>=0?"小間隙配合":gap>-30?"過渡／輕干涉":"干涉配合（緊）";
 var force=gap<0?Math.abs(gap)*18:0,wobble=Math.max(0,gap)/1000;
 clear();var cx=360,cy=180,sc=15;
 circ(cx,cy,hole/2*sc,"#f6ecdd","#8a5a33");circ(cx,cy,shaft/2*sc,gap<0?"#b23a2a":"#2f6f8f");
 txt("孔 "+fmt(hole,2)+" mm",cx,cy-hole/2*sc-14,"#8a5a33","center");
 txt("軸 "+fmt(shaft,2)+" mm",cx,cy+6,"#fff","center",16);
 if(gap>60)txt("縫隙看得出來，會晃",cx,cy+hole/2*sc+30,"#b8860b","center");
 if(gap<-30)txt("干涉量太大，硬壓會裂",cx,cy+hole/2*sc+30,"#b23a2a","center");
 metrics([["間隙（孔−軸）",fmt(gap,0)+" µm"],["配合種類",type],
  ["預估壓入力道",force?fmt(force,0)+" N":"手推可入"],["晃動量約",fmt(wobble,3)+" mm"]]);
 var ok=(use==="rotate"&&gap>=10&&gap<=80)||(use==="locate"&&gap>=-10&&gap<=30)||(use==="press"&&gap<0&&gap>=-40);
 verdict(ok?"這個配合符合用途需求。記住：圖面要標公差範圍，不是只寫一個數字。":
  use==="rotate"&&gap<10?"要轉動的軸不能這麼緊，會卡死或燒軸承，間隙至少留 10µm 以上。":
  use==="press"&&gap>=0?"壓配需要干涉（軸比孔大），現在是鬆的，壓進去也會掉。":
  "配合與用途不匹配，調整軸徑或孔徑再試。",ok?"":"warn");
}
""")

lab(slug="laser-kerf",cat="make",title="雷射切割 Kerf：切縫吃掉的尺寸",
 goal="算出 kerf 對卡榫鬆緊的影響，學會補償設計尺寸。",
 mis="圖上尺寸就是成品尺寸，畫多少切多少。",q="卡榫畫 3mm、槽也畫 3mm，為什麼組起來鬆鬆的？",time="25 分鐘",
 mat="雷射切割機（教師操作）、3mm 椴木板、游標卡尺",safe="雷射切割由教師操作，盯著機器不可離開；注意通風與防火。",
 close="雷射光束有寬度，設計時要先把切縫算進去。",
 hint="調 kerf、卡榫與槽的設計寬度，開關補償，看實際鬆緊。",
 controls=[R("kerf","Kerf 切縫寬度",0.05,0.40,0.01,0.15," mm"),R("tab","卡榫設計寬度",2.6,3.4,0.01,3.00," mm"),
  R("slot","槽設計寬度",2.6,3.4,0.01,3.00," mm"),S("comp","Kerf 補償",[["0","不補償"],["1","已補償（圖面外擴 kerf/2）"]])],
 js=r"""
function update(){var kerf=v("kerf"),tab=v("tab"),slot=v("slot"),comp=sv("comp")==="1";
 var tabAct=comp?tab:tab-kerf,slotAct=comp?slot:slot+kerf,gap=(slotAct-tabAct)*1000;
 var fit=Math.abs(gap)<=60?"剛好（手壓可入）":gap>60?"太鬆（會晃）":"太緊（壓不進／會裂）";
 clear();var sc=90,cx=360;
 rect(cx-slotAct*sc/2-160,90,160,190,"#d9b98a","#8a5a33");rect(cx+slotAct*sc/2,90,160,190,"#d9b98a","#8a5a33");
 txt("板材（槽）",cx-180,76,"#8a5a33");txt("實際槽寬 "+fmt(slotAct,2)+" mm",cx,320,"#2b2622","center");
 rect(cx-tabAct*sc/2,150,tabAct*sc,130,gap<-60?"#b23a2a":"#c75b26","#8a5a33");
 txt("卡榫實際 "+fmt(tabAct,2)+" mm",cx,140,"#c75b26","center");
 if(gap>60){txt("← 縫隙 →",cx,120,"#b8860b","center")}
 metrics([["卡榫實際寬度",fmt(tabAct,3)+" mm"],["槽實際寬度",fmt(slotAct,3)+" mm"],
  ["間隙（槽−榫）",fmt(gap,0)+" µm"],["配合判斷",fit]]);
 verdict(comp?"補償後圖面尺寸＝成品尺寸。實務上先切測試片量 kerf，再批次生產。":
  gap>60?"沒補償時卡榫被切小、槽被切大，雙倍誤差——這就是鬆動來源。每邊補 kerf/2 = "+fmt(kerf/2,3)+" mm。":
  fit,comp?"":(Math.abs(gap)<=60?"":"warn"));
}
""")

lab(slug="print-orientation",cat="make",title="3D 列印方向：印得出來不等於堅固",
 goal="比較列印方向對強度、支撐量與列印時間的影響。",
 mis="印得出來就一樣堅固，方向隨便擺。",q="掛勾為什麼要躺著印，站著印一拉就斷？",time="25 分鐘",
 mat="3D 列印機、PLA 線材、不同方向印的測試掛勾",safe="噴頭高溫勿摸；列印中不要伸手進機台。",
 close="FDM 的層間是弱點，方向決定力怎麼穿過層與層。",
 hint="選列印方向、填充率與層高，看強度、支撐、時間與材料用量。",
 controls=[S("ori","列印方向（受力方向）",[["flat","平躺（力沿層面）"],["side","側躺 45°"],["upright","直立（力拉開層間）"]]),
  R("infill","填充率",10,100,5,30," %"),R("layer","層高",0.08,0.32,0.04,0.20," mm"),R("size","零件體積",10,120,5,40," cm³")],
 js=r"""
function update(){var ori=sv("ori"),infill=v("infill"),layer=v("layer"),size=v("size");
 var oriF={flat:1,side:0.72,upright:0.45}[ori],supportF={flat:0.03,side:0.14,upright:0.22}[ori];
 var strength=52*oriF*(0.35+0.65*infill/100); // MPa 等效抗拉
 var matG=size*1.24*(0.25+0.75*infill/100)*(1+supportF);
 var timeH=size*(0.25+0.75*infill/100)*0.16*(0.2/layer)*(1+supportF*1.5);
 clear();var cx=300,cy=190;
 ctx.save();ctx.translate(cx,cy);ctx.rotate(ori==="upright"?Math.PI/2:ori==="side"?Math.PI/4:0);
 for(var i=0;i<9;i++)rect(-110,-72+i*16,220,13,i%2?"#e8a06a":"#c75b26");
 txt("層紋方向",0,110,"#8a5a33","center");ctx.restore();
 line(560,90,560,210,"#b23a2a",4);txt("拉力 ↓",560,80,"#b23a2a","center");
 txt(ori==="upright"?"拉力把層與層撕開":ori==="flat"?"拉力沿著層面，最強":"斜向受力，居中",560,250,"#2b2622","center",14);
 metrics([["等效抗拉強度",fmt(strength,0)+" MPa"],["支撐材比例",fmt(supportF*100,0)+" %"],
  ["材料用量",fmt(matG,0)+" g"],["預估列印時間",fmt(timeH,1)+" 小時"]]);
 verdict(ori==="upright"?"直立印強度只剩約 45%，層間剝離是 FDM 的死穴——受力件優先平躺。":
  infill>70?"填充拉到 "+infill+"% 強度增益有限，時間與材料卻翻倍，30–40% 通常夠了。":
  "方向對了，低填充也能很堅固。",ori==="upright"?"warn":"");
}
""")

lab(slug="material-selection",cat="make",title="材料選擇：最硬不一定最好",
 goal="用樑彎曲公式比較材料的強度、重量、成本與變形。",
 mis="最硬的材料最好，全部用金屬就對了。",q="飛機為什麼不用鋼？手機殼為什麼不用木頭？",time="30 分鐘",
 mat="PLA、椴木板、壓克力、鋁條樣品、秤、砝碼",safe="壓克力受力會脆裂，測試時戴護目鏡、不要站在正前方。",
 close="選材料是在強度、重量、成本、加工之間找平衡點。",
 hint="選材料、調載重、跨距與厚度，看應力、變形、安全係數與成本。",
 controls=[S("mat","材料",[["pla","PLA（3D 列印）"],["wood","椴木合板"],["acrylic","壓克力"],["alu","鋁合金"],["steel","鋼"]]),
  R("load","中央載重",1,50,1,10," kg"),R("span","跨距",100,600,20,300," mm"),R("thick","厚度",2,20,1,6," mm")],
 js=r"""
function update(){var mat=sv("mat"),load=v("load"),span=v("span"),t=v("thick"),w=40;
 var M={pla:[3.5,50,1240,600],wood:[9,40,650,180],acrylic:[3.2,70,1180,350],alu:[69,240,2700,220],steel:[200,400,7850,60]}[mat];
 // E GPa, 強度 MPa, 密度 kg/m3, 成本 NT$/kg
 var F=load*9.8,L=span/1000,tt=t/1000,ww=w/1000,I=ww*Math.pow(tt,3)/12;
 var stress=(F*L/4)*(tt/2)/I/1e6,defl=F*Math.pow(L,3)/(48*M[0]*1e9*I)*1000;
 var mass=M[2]*L*ww*tt,cost=mass*M[3],sf=M[1]/stress;
 clear();var x0=90,x1=630,y=150,sag=Math.min(90,defl*6);
 line(x0,y+70,x0-18,y+110,"#2b2622",4);line(x1,y+70,x1+18,y+110,"#2b2622",4);
 ctx.strokeStyle=sf<1?"#b23a2a":"#c75b26";ctx.lineWidth=Math.max(4,t);ctx.beginPath();
 ctx.moveTo(x0,y);ctx.quadraticCurveTo((x0+x1)/2,y+sag*2,x1,y);ctx.stroke();
 line(360,y+sag,360,y+sag+44,"#b23a2a",3);txt(load+" kg ↓",360,y+sag+68,"#b23a2a","center",16);
 txt("下沉 "+fmt(defl,1)+" mm",360,60,"#2f6f8f","center",16);
 metrics([["彎曲應力",fmt(stress,1)+" MPa"],["材料強度",M[1]+" MPa"],["安全係數",fmt(sf,2)],
  ["下沉量",fmt(defl,1)+" mm"],["重量 / 成本",fmt(mass*1000,0)+" g / NT$"+fmt(cost,0)]]);
 verdict(sf<1?"應力超過材料強度，會斷或永久變形。加厚（厚度影響是三次方）最有效。":
  defl>span/50?"沒斷但下沉太多，剛性不足——E 值低的材料常見問題。":
  mat==="steel"&&load<20?"鋼當然撐得住，但重量是鋁的近 3 倍，這個載重用鋁或木頭就夠。":
  "強度與變形都在合理範圍，材料選得剛剛好。",sf<1?"bad":defl>span/50?"warn":"");
}
""")

lab(slug="box-net-design",cat="make",title="展開圖設計：盒子不只是六個面",
 goal="算出紙盒展開圖尺寸、材料用量與板材利用率。",
 mis="盒子就是六個面，面積加起來就是材料。",q="為什麼展開圖排版方式會影響一張板能做幾個盒子？",time="30 分鐘",
 mat="厚紙板、尺、美工刀、切割墊、白膠",safe="美工刀朝外切、手指離開刀路；用鋼尺當導引。",
 close="展開圖要算黏貼邊、排版與廢料，材料帳才會準。",
 hint="調盒子長寬高、黏貼邊與板材大小，看展開尺寸與利用率。",
 controls=[R("L","盒長",4,30,1,12," cm"),R("W","盒寬",4,30,1,9," cm"),R("H","盒高",3,25,1,7," cm"),
  R("tab","黏貼邊寬",0.5,3,0.5,1.5," cm"),S("sheet","板材大小",[["60x40","60×40 cm"],["90x60","90×60 cm"],["30x30","30×30 cm"]])],
 js=r"""
function update(){var L=v("L"),W=v("W"),H=v("H"),tab=v("tab"),sheet=sv("sheet").split("x").map(Number);
 var netW=2*W+2*H+tab,netH=L+2*H; // 十字展開外框（簡化模型）
 var area=2*(L*W+L*H+W*H)+tab*(L+2*H)*0.8,vol=L*W*H;
 var perSheet=Math.floor(sheet[0]/netW)*Math.floor(sheet[1]/netH);
 var alt=Math.floor(sheet[0]/netH)*Math.floor(sheet[1]/netW);perSheet=Math.max(perSheet,alt);
 var util=perSheet?perSheet*area/(sheet[0]*sheet[1])*100:0;
 clear();var sc=Math.min(560/netW,270/netH),ox=(720-netW*sc)/2,oy=36;
 function face(x,y,w,h,c,label){rect(ox+x*sc,oy+y*sc,w*sc,h*sc,c,"#8a5a33");txt(label,ox+(x+w/2)*sc,oy+(y+h/2)*sc+5,"#2b2622","center",13)}
 face(H,0,L,H,"#f6ecdd","上蓋");face(0,H,H,L,"#e9d9bd","左");face(H,H,L,L,"#f0c9a6","盒底");
 face(H+L,H,H,L,"#e9d9bd","右");face(H,H+L,L,H,"#f6ecdd","前");face(H+L+H,H,tab,L,"#cfe0d2","黏貼邊");
 txt("展開外框 "+fmt(netW,1)+" × "+fmt(netH,1)+" cm",360,oy+netH*sc+28,"#2b2622","center");
 metrics([["盒子容積",fmt(vol,0)+" cm³"],["展開圖面積",fmt(area,0)+" cm²"],
  ["一張板可做",perSheet+" 個"],["材料利用率",fmt(util,0)+" %"]]);
 verdict(perSheet===0?"展開圖比板材還大，一個都做不出來——縮小盒子或換大板。":
  util<45?"利用率偏低，廢料很多：試著改盒子比例或轉方向排版。":
  "排版利用率不錯。別忘了黏貼邊也要算進材料，這是新手最常漏的。",perSheet===0?"bad":util<45?"warn":"");
}
""")

lab(slug="bom-cost",cat="make",title="BOM 成本估算：材料費只是冰山",
 goal="用零件清單加總成本、重量，並算量產折扣與售價。",
 mis="成本只有材料費，零件加起來就是售價。",q="做 1 個和做 100 個，單價為什麼差這麼多？",time="30 分鐘",
 mat="零件型錄或購物網站價格、秤、試算表",safe="線上比價注意運費與最低訂購量；不要用來路不明的電池。",
 close="BOM 是產品的帳本：零件、運費、耗損、工時都要進去。",
 hint="調各零件數量、生產批量與毛利率，看單機成本與建議售價。",
 controls=[R("motor","馬達數量（NT$120/顆）",0,6,1,2," 顆"),R("sensor","感測器數量（NT$85/顆）",0,8,1,3," 顆"),
  R("board","控制板（NT$350/片）",0,3,1,1," 片"),R("batch","生產批量",1,200,1,20," 台"),R("margin","目標毛利率",10,80,5,40," %")],
 js=r"""
function update(){var motor=v("motor"),sensor=v("sensor"),board=v("board"),batch=v("batch"),margin=v("margin");
 var parts=motor*120+sensor*85+board*350+95; // +電池與線材固定 95
 var discount=batch>=100?0.78:batch>=50?0.85:batch>=20?0.92:1;
 var shipPer=300/batch,contingency=0.08;
 var unit=parts*discount*(1+contingency)+shipPer;
 var price=unit/(1-margin/100),weight=motor*45+sensor*12+board*28+120;
 bars([["馬達",motor*120,"#c75b26"],["感測器",sensor*85,"#b8860b"],["控制板",board*350,"#3f7d5a"],["電池線材",95,"#2f6f8f"]],
  Math.max(motor*120,sensor*85,board*350,95,1)," 元");
 metrics([["零件小計（未折扣）","NT$"+fmt(parts,0)],["批量折扣",fmt((1-discount)*100,0)+" % off"],
  ["單機成本（含耗損/運費）","NT$"+fmt(unit,0)],["建議售價（毛利 "+margin+"%）","NT$"+fmt(price,0)],
  ["單機重量",fmt(weight,0)+" g"],["整批總成本","NT$"+fmt(unit*batch,0)]]);
 verdict(batch<20?"小批量沒有折扣、運費攤不掉，單機成本最高——這就是原型貴的原因。":
  "批量 "+batch+" 台拿到 "+fmt((1-discount)*100,0)+"% 折扣。別忘了耗損 8% 與運費，漏算就虧錢。",batch<5?"warn":"");
}
""")

# ---------- E 產品與使用者 ----------
lab(slug="ergonomics-size",cat="product",title="人因尺寸：手的大小決定設計",
 goal="依手掌尺寸推估合適的握把直徑與按鈕間距。",
 mis="一個尺寸適合所有人，大人能用小孩也能用。",q="為什麼兒童剪刀和成人剪刀握把差這麼多？",time="20 分鐘",
 mat="尺、不同粗細的握把（筆、寶特瓶、球棒）、按鈕板",safe="量手掌時輕輕量就好，不要用力壓。",
 close="尺寸要配合使用者的身體，不是配合設計者的想像。",
 hint="調手掌長、握把直徑與按鈕間距，看舒適分數與誤觸率。",
 controls=[R("hand","手掌長（腕到中指尖）",12,23,0.5,18," cm"),R("grip","握把直徑",15,65,1,34," mm"),
  R("spacing","按鈕間距（中心距）",8,35,1,18," mm"),R("btn","按鈕直徑",6,30,1,14," mm")],
 js=r"""
function update(){var hand=v("hand"),grip=v("grip"),spacing=v("spacing"),btn=v("btn");
 var optGrip=hand*1.9; // mm 經驗式：手長 cm ×1.9
 var gripScore=Math.exp(-Math.pow((grip-optGrip)/14,2))*100;
 var fingerW=hand*0.95,errRate=Math.max(0,Math.min(60,(fingerW+btn-spacing*1.15)*2.2));
 var comfort=Math.round(gripScore*0.65+(100-errRate*1.4)*0.35);
 clear();var cx=250,cy=185;
 ctx.strokeStyle="#c75b26";ctx.lineWidth=3;ctx.beginPath();ctx.arc(cx,cy,grip*1.7,0,7);ctx.stroke();
 ctx.setLineDash([5,5]);ctx.strokeStyle="#3f7d5a";ctx.beginPath();ctx.arc(cx,cy,optGrip*1.7,0,7);ctx.stroke();ctx.setLineDash([]);
 txt("你的握把 Ø"+grip+"mm",cx,cy-grip*1.7-16,"#c75b26","center");
 txt("建議 Ø"+fmt(optGrip,0)+"mm（綠圈）",cx,cy+optGrip*1.7+30,"#3f7d5a","center");
 for(var i=0;i<3;i++){var x=480+i*spacing*3.2;circ(x,170,btn*1.6,"#2f6f8f");txt("按鈕",x,170+btn*1.6+22,"#2b2622","center",12)}
 txt("間距 "+spacing+" mm",480+spacing*3.2,96,"#2b2622","center");
 metrics([["建議握把直徑",fmt(optGrip,0)+" mm"],["握持舒適分數",fmt(gripScore,0)+" / 100"],
  ["預估誤觸率",fmt(errRate,0)+" %"],["整體人因分數",comfort+" / 100"]]);
 verdict(grip<optGrip-14?"握把太細，手指要過度彎曲用力，久握手痠——兒童產品常見問題。":
  grip>optGrip+14?"握把太粗，手指包不住、施力不穩。":
  errRate>18?"按鈕太擠，誤觸率 "+fmt(errRate,0)+"%，拉開間距或縮小按鈕。":
  "尺寸配合這雙手。設計時要決定服務哪個百分位的使用者（通常 5–95%）。",
  comfort<55?"warn":"");
}
""")

lab(slug="accessible-switch",cat="product",title="無障礙開關：讓每個人都能操作",
 goal="依使用者能力選開關型式，用 Fitts 定律估操作時間與成功率。",
 mis="無障礙是附加功能，做完產品再補就好。",q="只能吹氣的使用者，要怎麼「按」下開關？",time="25 分鐘",
 mat="大按鈕開關、微動開關、吸管吹氣開關示範、計時器",safe="吹氣開關注意衛生，一人一支吸管，用完即丟。",
 close="操作方式要配合人的能力，不是要求人配合機器。",
 hint="選使用者能力與開關型式，調目標大小與距離，看成功率與操作時間。",
 controls=[S("ability","使用者能力",[["finger","手指可精準按"],["palm","手掌可推壓"],["head","頭部可移動"],["blow","只能吹氣"]]),
  S("sw","開關型式",[["big","大按鈕（手掌壓）"],["small","小按鈕（指尖）"],["joystick","搖桿"],["sip","吹氣開關"]]),
  R("size","目標大小",1,12,0.5,6," cm"),R("dist","移動距離",5,60,1,25," cm")],
 js=r"""
function update(){var ab=sv("ability"),sw=sv("sw"),size=v("size"),dist=v("dist");
 var match={finger:{big:.95,small:.98,joystick:.95,sip:.7},palm:{big:.97,small:.45,joystick:.6,sip:.75},
  head:{big:.8,small:.2,joystick:.55,sip:.85},blow:{big:.05,small:.02,joystick:.03,sip:.95}}[ab][sw];
 var fitts=0.2+0.15*Math.log2(dist/size+1); // Fitts law 秒
 var sizeBonus=Math.min(1,size/6);var success=match*(0.55+0.45*sizeBonus)*100;
 var time=fitts/Math.max(0.05,match);
 bars([["配對適合度 %",match*100,"#c75b26"],["預估成功率 %",success,"#3f7d5a"],["操作時間 s×10",time*10,"#2f6f8f"]],100);
 metrics([["能力×開關配對",fmt(match*100,0)+" %"],["預估成功率",fmt(success,0)+" %"],
  ["單次操作時間約",fmt(time,1)+" 秒"],["Fitts 難度指數",fmt(Math.log2(dist/size+1),1)+" bits"]]);
 verdict(match<0.3?"這個組合幾乎不能用——不是使用者不行，是開關選錯了。換一種輸入方式。":
  success>85?"配對良好：目標夠大、方式對路，成功率 "+fmt(success,0)+"%。":
  "可以用但吃力：加大目標、縮短距離，或換更適合的開關。",match<0.3?"bad":success<60?"warn":"");
}
""")

lab(slug="poka-yoke",cat="product",title="防呆設計：讓錯誤裝不進去",
 goal="比較防呆手法對裝反錯誤率的影響，用模擬驗證。",
 mis="使用者小心一點就好，裝反是使用者的錯。",q="USB-C 為什麼正反都能插？舊 USB 為什麼總是插反？",time="20 分鐘",
 mat="電池盒、不同插頭、樂高積木（不對稱卡榫）",safe="電池裝反可能漏液，示範用沒電的電池。",
 close="好的設計讓錯誤不可能發生，而不是事後責怪使用者。",
 hint="選防呆手法、調使用者匆忙程度，模擬 200 次安裝的錯誤次數。",
 controls=[S("design","防呆手法",[["none","對稱設計（無防呆）"],["color","顏色標示"],["label","文字標籤"],["shape","形狀不對稱（缺口/凸點）"],["keyed","物理卡榫（裝反進不去）"]]),
  R("hurry","使用者匆忙程度",0,100,5,50," %"),R("light","環境光線",10,100,5,70," %")],
 js=r"""
function update(){var design=sv("design"),hurry=v("hurry")/100,light=v("light")/100;
 var base={none:.5,color:.18,label:.22,shape:.03,keyed:0}[design];
 var p=base*(0.5+hurry)*(design==="color"||design==="label"?(1.6-light):1);
 p=Math.min(0.95,p);var rnd=seeded(7),errors=0;
 for(var i=0;i<200;i++)if(rnd()<p)errors++;
 clear();var cx=360,cy=170;
 rect(cx-130,cy-60,260,120,"#f6ecdd","#8a5a33");
 if(design==="shape"||design==="keyed"){rect(cx+96,cy-60,34,44,"#c75b26");txt("缺口",cx+113,cy-74,"#c75b26","center",13)}
 if(design==="color"){circ(cx-80,cy,20,"#b23a2a");circ(cx+80,cy,20,"#2b2622");txt("+ 紅",cx-80,cy+48,"#b23a2a","center");txt("− 黑",cx+80,cy+48,"#2b2622","center")}
 if(design==="label"){txt("+  正極",cx-80,cy+6,"#2b2622","center",17);txt("−  負極",cx+80,cy+6,"#2b2622","center",17)}
 if(design==="none"){circ(cx-80,cy,20,"#cccccc","#8a5a33");circ(cx+80,cy,20,"#cccccc","#8a5a33");txt("長得一模一樣…",cx,cy+92,"#6f6259","center")}
 txt("模擬 200 次安裝",cx,52,"#2b2622","center",16);
 metrics([["單次裝反機率",fmt(p*100,1)+" %"],["200 次中錯誤",errors+" 次"],
  ["每 1000 台預估錯誤",fmt(p*1000,0)+" 台"]]);
 verdict(design==="keyed"?"物理卡榫讓錯誤「裝不進去」，機率直接歸零——這是防呆的最高境界。":
  design==="shape"?"形狀不對稱幾乎不用看就能裝對，匆忙或暗處都有效。":
  "靠標示防呆，匆忙、光線差、看不懂文字時就失效。升級到形狀防呆吧。",
  p>0.15?"bad":p>0.05?"warn":"");
}
""")

lab(slug="prototype-ab",cat="product",title="原型迭代 A/B：用數據選版本",
 goal="用成功率與信賴區間判斷哪一版設計真的比較好。",
 mis="第一版就該完美，改版代表失敗。",q="A 版成功率 80%、B 版 90%，各測 10 人，能宣布 B 獲勝嗎？",time="25 分鐘",
 mat="兩版原型、任務清單、紀錄表",safe="測試前告知參與者可隨時停止；不拍臉部特寫。",
 close="迭代不是失敗，是用小成本買到真資訊。",
 hint="調兩版成功率、測試人數與成本差，看信賴區間與勝負是否顯著。",
 controls=[R("a","A 版任務成功率",30,100,1,70," %"),R("b","B 版任務成功率",30,100,1,85," %"),
  R("n","每版測試人數",5,100,1,20," 人"),R("cost","B 版成本增加",-30,100,5,15," %")],
 js=r"""
function wilson(p,n){var z=1.96,d=1+z*z/n,c=(p+z*z/(2*n))/d,h=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return[c-h,c+h]}
function update(){var a=v("a")/100,b=v("b")/100,n=v("n"),cost=v("cost");
 var wa=wilson(a,n),wb=wilson(b,n);
 var se=Math.sqrt(a*(1-a)/n+b*(1-b)/n),z=(b-a)/se,sig=Math.abs(z)>1.96;
 clear();function bar(x,p,w,color,label){var base=300,h=p*220;rect(x,base-h,90,h,color);
  var y1=base-w[1]*220,y2=base-w[0]*220;line(x+45,y1,x+45,y2,"#2b2622",3);
  line(x+30,y1,x+60,y1,"#2b2622",3);line(x+30,y2,x+60,y2,"#2b2622",3);
  txt(label,x+45,base+26,"#2b2622","center");txt(fmt(p*100,0)+"%",x+45,base-h-12,color,"center",17)}
 bar(190,a,wa,"#2f6f8f","A 版");bar(430,b,wb,"#c75b26","B 版");
 txt("誤差線 = 95% 信賴區間",360,44,"#6f6259","center",14);
 metrics([["A 版信賴區間",fmt(wa[0]*100,0)+"–"+fmt(wa[1]*100,0)+" %"],
  ["B 版信賴區間",fmt(wb[0]*100,0)+"–"+fmt(wb[1]*100,0)+" %"],
  ["差異顯著性 z 值",fmt(z,2)],["結論",sig?(b>a?"B 顯著較好":"A 顯著較好"):"證據不足"]]);
 verdict(!sig?"信賴區間重疊、z 值未達 1.96：現在宣布勝負是擲骰子，增加測試人數再說。":
  b>a&&cost>40?"B 顯著較好，但成本增加 "+cost+"%，要算這 "+fmt((b-a)*100,0)+" 個百分點值不值。":
  "差異顯著，可以用數據說服團隊選這一版。",!sig?"warn":"");
}
""")

lab(slug="user-testing",cat="product",title="使用者測試：觀察勝過詢問",
 goal="估算測試人數與方法對問題發現率的影響。",
 mis="問「你喜歡嗎」就是使用者測試。",q="測 5 個人能找到多少問題？測 30 人呢？",time="25 分鐘",
 mat="原型、任務卡、觀察紀錄表、計時器",safe="先取得同意再記錄；不引導、不責怪受測者。",
 close="看使用者怎麼做，比聽他說喜歡什麼更接近真相。",
 hint="調受測人數、方法與任務難度，看預估問題發現率與成本。",
 controls=[R("n","受測人數",1,30,1,5," 人"),S("method","測試方法",[["observe","觀察任務操作"],["think","放聲思考法"],["ask","問卷問喜好"]]),
  R("mins","每人測試時間",5,60,5,20," 分鐘")],
 js=r"""
function update(){var n=v("n"),method=sv("method"),mins=v("mins");
 var p={observe:.31,think:.38,ask:.08}[method]; // 單人發現單一問題機率（Nielsen 模型量級）
 var found=1-Math.pow(1-p,n),issues=12,totalH=n*mins/60;
 var pts=[];for(var i=1;i<=30;i++)pts.push((1-Math.pow(1-p,i))*100);
 plot([[pts,"#c75b26","發現率 %"]],0,105,"問題發現率 vs 人數（紅點=目前）");
 var x=64+(695-64)*(n-1)/29,y=316-(316-34)*found*100/105;circ(x,y,7,"#b23a2a");
 metrics([["單人發現率 p",fmt(p*100,0)+" %"],["預估發現問題",fmt(found*issues,1)+" / "+issues+" 個"],
  ["總測試時間",fmt(totalH,1)+" 小時"],["再加 1 人的邊際收益",fmt((Math.pow(1-p,n)-Math.pow(1-p,n+1))*100,1)+" %"]]);
 verdict(method==="ask"?"問喜好發現率最低：人會禮貌說好，但操作時卡住的地方不會自己說出來。":
  n>=15?"人數邊際收益遞減，15 人後新問題很少——不如把預算留給改版後再測一輪。":
  "5 人左右是甜蜜點：找到多數大問題，改完再測下一輪。",method==="ask"?"warn":"");
}
""")

lab(slug="repairable-design",cat="product",title="可維修設計：拆得開才用得久",
 goal="比較螺絲、卡扣、膠合對拆解時間、損壞率與維修成本的影響。",
 mis="黏死比較堅固耐用，拆不開代表做得好。",q="電池壞了整台丟掉，問題出在電池還是設計？",time="20 分鐘",
 mat="舊玩具或電子產品（斷電）、螺絲起子組、撬棒",safe="拆解前移除電池；不要拆鋰電池本體；小心彈簧零件彈出。",
 close="可維修是設計出來的：固定方式決定產品壽命。",
 hint="選固定方式、調螺絲數與零件價格，看拆解時間與維修成本。",
 controls=[S("join","固定方式",[["screw","螺絲"],["snap","卡扣"],["glue","膠合"],["weld","超音波熔接"]]),
  R("screws","螺絲數量",0,24,1,6," 顆"),R("part","待換零件價格",50,3000,50,600," 元"),R("product","整機價格",500,20000,500,5000," 元")],
 js=r"""
function update(){var join=sv("join"),screws=v("screws"),part=v("part"),product=v("product");
 var base={screw:[2,3],snap:[4,15],glue:[18,55],weld:[25,80]}[join]; // 基礎分鐘, 損壞率%
 var time=base[0]+(join==="screw"?screws*0.7:0),damage=base[1]+(join==="screw"&&screws>16?8:0);
 var repairCost=part+time*8+damage/100*product*0.3;
 var score=Math.max(0,Math.round(100-time*1.6-damage*0.8));
 clear();for(var i=0;i<4;i++){var y=80+i*58,gap=join==="screw"?14:join==="snap"?8:2;
  rect(200,y,320,40,["#c75b26","#e8a06a","#3f7d5a","#2f6f8f"][i]);}
 if(join==="screw")for(var s=0;s<Math.min(screws,10);s++)circ(230+s*30,66,6,"#2b2622");
 txt(join==="screw"?"螺絲可重複拆裝":join==="snap"?"卡扣拆幾次就鬆":join==="glue"?"膠合拆開常傷殼":"熔接等於一次性",360,340,"#2b2622","center",16);
 metrics([["預估拆解時間",fmt(time,0)+" 分鐘"],["拆壞機率",fmt(damage,0)+" %"],
  ["維修總成本約","NT$"+fmt(repairCost,0)],["可維修分數",score+" / 100"]]);
 verdict(repairCost>product*0.6?"維修成本超過新機六成，使用者會直接丟掉——設計把產品變成一次性。":
  join==="screw"?"螺絲是最友善的固定：慢一點，但可重複拆裝、零件可換。":
  "固定方式省了組裝時間，卻把成本轉嫁給維修與環境。",repairCost>product*0.6?"bad":score<50?"warn":"");
}
""")

# ---------- F 專題整合與永續 ----------
lab(slug="desktop-car",cat="project",title="桌面小車整合：全系統一起算",
 goal="把齒輪比、輪徑、重量與電池一起算出速度、加速與續航。",
 mis="各零件都選最強，整車就會最強。",q="換大輪子變快了，為什麼爬坡反而沒力？",time="35 分鐘",
 mat="TT 馬達、齒輪、輪子、電池盒、底盤、捲尺",safe="測試跑道清空；電池接線注意極性與短路。",
 close="系統設計是取捨的藝術，單點最強不等於整體最強。",
 hint="調齒輪比、輪徑、車重與電池，看極速、爬坡力與續航的拉扯。",
 controls=[R("ratio","減速比",1,30,1,10," : 1"),R("wheel","輪徑",30,100,5,65," mm"),
  R("mass","車重",200,2000,50,600," g"),R("batt","電池能量",2,40,1,10," Wh")],
 js=r"""
function update(){var ratio=v("ratio"),wheel=v("wheel"),mass=v("mass")/1000,batt=v("batt");
 var motorRpm=8000,motorTq=0.012,eff=0.8;
 var wheelRpm=motorRpm/ratio,speed=wheelRpm/60*Math.PI*wheel/1000; // m/s
 var wheelTq=motorTq*ratio*eff,force=wheelTq/(wheel/2000);
 var accel=force/mass,slope=Math.asin(Math.min(1,force/(mass*9.8)))*180/Math.PI;
 var power=3.2+mass*2.2+speed*1.1,runtime=batt*0.85/power;
 clear();var cx=300,cy=250,r=wheel*0.85;
 circ(cx-120,cy,r,"#2b2622");circ(cx-120,cy,r*0.45,"#f0c9a6");circ(cx+130,cy,r,"#2b2622");circ(cx+130,cy,r*0.45,"#f0c9a6");
 rect(cx-170,cy-r-56,340,50,"#c75b26");txt("桌面小車",cx,cy-r-24,"#fff","center",17);
 line(60,cy+r,660,cy+r,"#8a5a33",3);
 txt("極速 "+fmt(speed*3.6,1)+" km/h",560,90,"#3f7d5a","center",18);
 metrics([["極速",fmt(speed,2)+" m/s（"+fmt(speed*3.6,1)+" km/h）"],["輪端推力",fmt(force,1)+" N"],
  ["加速度約",fmt(accel,1)+" m/s²"],["可爬坡度約",fmt(slope,0)+"°"],["續航約",fmt(runtime,1)+" 小時"]]);
 verdict(force<mass*9.8*0.15?"推力不足，起步與爬坡會很吃力：加大減速比或縮小輪徑。":
  speed>3?"極速很高但桌面跑道煞不住，記得留煞車距離。":
  "速度、推力、續航取得平衡。改一個參數，其他全部跟著動——這就是系統。",force<mass*9.8*0.15?"warn":"");
}
""")

lab(slug="auto-watering",cat="project",title="自動澆水系統：水與電的預算",
 goal="用土壤濕度門檻、水箱與耗電預算設計自動澆水。",
 mis="自動就是不用維護，裝好就忘記它。",q="水箱多久要補一次？這算不算「自動」？",time="30 分鐘",
 mat="土壤濕度感測器、小水泵、繼電器、水箱、盆栽",safe="水電分離：電子部分遠離水箱；水泵不要空轉太久。",
 close="自動化把工作從「每天澆水」變成「定期補水與檢查」。",
 hint="調澆水門檻、盆土體積、蒸散量與水箱大小，模擬 14 天濕度。",
 controls=[R("th","澆水門檻（濕度低於）",10,70,1,35," %"),R("soil","盆土體積",1,20,1,5," L"),
  R("evap","每日蒸散量",0.1,2,0.1,0.5," L/天"),R("tank","水箱容量",1,30,1,10," L")],
 js=r"""
function update(){var th=v("th"),soil=v("soil"),evap=v("evap"),tank=v("tank");
 var waterPer=soil*0.25,moist=65,pts=[],events=0,tankLeft=tank,emptyDay=-1;
 for(var d=0;d<14*4;d++){moist-=evap/soil*100/4*0.55;
  if(moist<th){if(tankLeft>=waterPer){moist=Math.min(85,moist+waterPer/soil*100*0.8);tankLeft-=waterPer;events++}
   else if(emptyDay<0)emptyDay=Math.floor(d/4)+1}
  moist=Math.max(5,moist);pts.push(moist)}
 var pumpMin=events*waterPer/1.2,energyWh=events*(5*(waterPer/1.2*60))/3600; // 5W泵, 1.2L/min
 plot([[pts,"#2f6f8f","土壤濕度 %"]],0,100,"14 天土壤濕度模擬");
 var yTh=316-(316-34)*th/100;ctx.setLineDash([6,5]);line(64,yTh,695,yTh,"#b23a2a",2);ctx.setLineDash([]);
 txt("門檻 "+th+"%",600,yTh-8,"#b23a2a");
 metrics([["14 天澆水次數",events+" 次"],["每次水量",fmt(waterPer,1)+" L"],
  ["水箱剩餘",fmt(tankLeft,1)+" L"],["水箱可用天數",emptyDay>0?"第 "+emptyDay+" 天見底":"14 天以上"],
  ["水泵總耗電",fmt(energyWh,2)+" Wh"]]);
 verdict(emptyDay>0?"水箱第 "+emptyDay+" 天就見底，植物之後渴著——加大水箱或降低門檻（少澆一點）。":
  th>55?"門檻太高，土壤一直很濕，根容易爛；多數植物 30–40% 再澆就好。":
  "系統能撐 14 天。記得排「補水檢查」行事曆，自動化不等於免維護。",emptyDay>0?"bad":th>55?"warn":"");
}
""")

lab(slug="bridge-budget",cat="project",title="橋樑挑戰預算：載重除以成本",
 goal="在材料預算內設計橋，比較載重／成本比。",
 mis="用最多材料就會贏，預算只是限制。",q="同樣預算，買粗材料還是買更多斜撐？",time="35 分鐘",
 mat="冰棒棍或竹籤、熱熔膠、砝碼、預算表",safe="載重測試站在側邊，不要把手伸到橋下。",
 close="工程的勝負是效率：每塊錢換到多少性能。",
 hint="選材料、調用量、跨距與結構型式，看承載、成本與效率比。",
 controls=[S("mat","材料",[["stick","冰棒棍（NT$2/支）"],["balsa","巴沙木條（NT$15/支）"],["steel","鋼條（NT$60/支）"]]),
  R("count","材料數量",10,200,5,60," 支"),R("span","跨距",30,120,5,60," cm"),
  S("design","結構型式",[["beam","平板樑"],["truss","桁架"],["arch","拱橋"]])],
 js=r"""
function update(){var mat=sv("mat"),count=v("count"),span=v("span"),design=sv("design");
 var M={stick:[2,0.9],balsa:[15,2.6],steel:[60,9]}[mat]; // 單價, 單支強度係數
 var designF={beam:0.35,truss:1,arch:0.85}[design];
 var cap=M[1]*Math.pow(count,0.72)*designF*Math.pow(60/span,1.5)*2.2; // kg
 var cost=count*M[0]+40,ratio=cap/cost*100;
 clear();var x0=80,x1=640,y=200,sag=Math.min(40,300/Math.max(cap,1));
 if(design==="arch"){ctx.strokeStyle="#c75b26";ctx.lineWidth=7;ctx.beginPath();ctx.arc(360,y+120,300,Math.PI*1.15,Math.PI*1.85);ctx.stroke()}
 line(x0,y,x1,y,"#8a5a33",7);
 if(design==="truss"){line(x0,y-64,x1,y-64,"#8a5a33",5);var p=8;
  for(var i=0;i<p;i++){var px=x0+(x1-x0)*i/p,pw=(x1-x0)/p;line(px,y,px+pw,y-64,"#c75b26",3.5);line(px,y-64,px,y,"#b8860b",3)}}
 line(x0,y,x0-20,y+56,"#2b2622",4);line(x1,y,x1+20,y+56,"#2b2622",4);
 rect(326,y+6,68,34,"#3f7d5a");txt(fmt(cap,1)+" kg",360,y+29,"#fff","center",15);
 txt("跨距 "+span+" cm",360,320,"#6f6259","center");
 metrics([["預估承載",fmt(cap,1)+" kg"],["總成本","NT$"+fmt(cost,0)],
  ["效率（每 NT$100 承載）",fmt(ratio,2)+" kg"],["結構效率係數",fmt(designF,2)]]);
 verdict(design==="beam"?"平板樑效率最低：同樣材料做成桁架，承載可以差近 3 倍。":
  mat==="steel"&&ratio<1?"鋼條強但貴，效率比被成本吃掉——比賽看的是比值不是絕對強度。":
  "效率不錯。材料用量有邊際遞減（指數 0.72），堆料到後面不划算。",design==="beam"?"warn":"");
}
""")

lab(slug="tiny-house-energy",cat="project",title="小屋能源預算：日夜平衡",
 goal="算太陽能發電、電池儲能與負載的日夜平衡。",
 mis="裝了太陽能就用不完電，越大片越好。",q="陰天三天沒太陽，小屋靠什麼撐？",time="30 分鐘",
 mat="小型太陽能板、USB 電流計、電池、LED 燈串",safe="電池接線防短路；太陽能板不要直視反光。",
 close="能源系統要算最差的那幾天，不是平均的那一天。",
 hint="調板子瓦數、日照、電池與負載，模擬 7 天電量進出。",
 controls=[R("panel","太陽能板功率",50,2000,50,400," W"),R("sun","等效日照時數",1,8,0.5,4," 小時/天"),
  R("batt","電池容量",0.5,20,0.5,5," kWh"),R("load","每日負載",0.5,15,0.5,3," kWh/天"),R("cloud","陰天程度",0,90,5,30," %")],
 js=r"""
function update(){var panel=v("panel"),sun=v("sun"),batt=v("batt"),load=v("load"),cloud=v("cloud")/100;
 var gen=panel/1000*sun*0.82,balance=gen-load,autonomy=batt*0.85/load;
 var soc=batt*0.7,pts=[],minSoc=100,weather=[1,0.9,1-cloud,1-cloud*1.2,0.95,1,1-cloud*0.8];
 for(var d=0;d<7;d++){soc+=gen*Math.max(0.05,weather[d])-load;soc=Math.max(0,Math.min(batt,soc));
  pts.push(soc/batt*100);minSoc=Math.min(minSoc,soc/batt*100)}
 plot([[pts,"#b8860b","電池電量 %"]],0,105,"7 天電池電量（中段陰天）");
 metrics([["每日發電約",fmt(gen,1)+" kWh"],["每日負載",fmt(load,1)+" kWh"],
  ["日結餘",fmt(balance,1)+" kWh"],["無日照可撐",fmt(autonomy,1)+" 天"],["7 天最低電量",fmt(minSoc,0)+" %"]]);
 verdict(minSoc<=2?"陰天期間電池見底會斷電：加大電池、減負載，或接受備援電源。":
  balance<0?"平均每天入不敷出 "+fmt(-balance,1)+" kWh，電池再大也只是延後斷電。":
  "日夜平衡成立。設計時用陰天情境驗證，不要只看晴天。",minSoc<=2||balance<0?"bad":"");
}
""")

lab(slug="scrap-reuse",cat="project",title="廢料再利用配對：廢料是放錯位置的材料",
 goal="把廢料清單配對到設計需求，算省下的錢與碳排。",
 mis="回收就是把東西丟進回收桶，之後不關我的事。",q="寶特瓶做花盆和回收再製，哪個比較省碳？為什麼？",time="25 分鐘",
 mat="紙箱、木料邊角、寶特瓶、鋁罐（清洗乾淨）、秤",safe="鋁罐邊緣銳利要包邊；廢料先清洗晾乾再使用。",
 close="再利用的價值在配對：對的材料用在對的地方。",
 hint="調四種廢料數量、選專案需求，看可用量、省錢與減碳。",
 controls=[R("cardboard","紙箱",0,20,1,6," kg"),R("wood","木料邊角",0,20,1,4," kg"),
  R("bottle","寶特瓶",0,50,1,12," 個"),R("can","鋁罐",0,50,1,8," 個"),
  S("project","專案需求",[["planter","花盆／種植"],["storage","收納盒"],["lamp","燈罩"],["car","小車車身"]])],
 js=r"""
function update(){var cb=v("cardboard"),wood=v("wood"),bottle=v("bottle"),can=v("can"),proj=sv("project");
 // 各專案對材料可用率與每單位省錢/減碳
 var use={planter:[0.2,0.5,0.95,0.6],storage:[0.95,0.8,0.3,0.4],lamp:[0.5,0.3,0.85,0.9],car:[0.7,0.85,0.4,0.5]}[proj];
 var amounts=[cb,wood,bottle*0.03,can*0.015]; // kg
 var usable=amounts.reduce(function(s,a,i){return s+a*use[i]},0);
 var total=amounts.reduce(function(s,a){return s+a},0);
 var saved=cb*use[0]*18+wood*use[1]*45+bottle*use[2]*3+can*use[3]*2; // NT$
 var co2=cb*use[0]*0.9+wood*use[1]*0.5+bottle*use[2]*0.08+can*use[3]*0.09; // kg CO2e
 bars([["紙箱可用 kg",cb*use[0],"#c75b26"],["木料可用 kg",wood*use[1],"#8a5a33"],
  ["寶特瓶可用 kg",bottle*0.03*use[2],"#2f6f8f"],["鋁罐可用 kg",can*0.015*use[3],"#3f7d5a"]],
  Math.max(cb,wood,1));
 metrics([["廢料總量",fmt(total,1)+" kg"],["本專案可用",fmt(usable,1)+" kg（"+fmt(total?usable/total*100:0,0)+"%）"],
  ["省下材料費約","NT$"+fmt(saved,0)],["減少碳排約",fmt(co2,1)+" kg CO₂e"]]);
 verdict(total>0&&usable/total<0.35?"這批廢料和專案需求配不起來——先看有什麼材料，再決定做什麼，順序反過來。":
  "配對率不錯。再利用省下再製的能源，通常比回收再製更省碳。",total>0&&usable/total<0.35?"warn":"");
}
""")

lab(slug="project-showcase",cat="project",title="專題展示檢查：好作品也要講得好",
 goal="用結構化檢查估算展示的理解度與風險，補齊缺口。",
 mis="作品好就不用講，評審自己會看。",q="三分鐘展示，你會先講什麼、砍掉什麼？",time="25 分鐘",
 mat="展示板、計時器、手機錄影回看",safe="錄影前徵得同意；展示區電線固定防絆倒。",
 close="展示是把你的思考過程，壓縮成別人聽得懂的故事。",
 hint="調證據數量、字體大小、講述時間與現場 demo 成功率，看展示分數。",
 controls=[R("evidence","數據證據（圖表/量測）",0,8,1,3," 項"),R("font","展示板最小字體",10,48,1,24," pt"),
  R("talk","講述時間",1,12,0.5,4," 分鐘"),R("demo","現場 demo 成功率",30,100,5,80," %"),
  S("structure","展示結構",[["full","問題→方法→數據→結論"],["demo","直接 demo 不講背景"],["story","只講故事沒數據"]])],
 js=r"""
function update(){var ev=v("evidence"),font=v("font"),talk=v("talk"),demo=v("demo"),st=sv("structure");
 var structScore={full:100,demo:55,story:45}[st];
 var evScore=Math.min(100,ev*22),readScore=font>=24?100:font>=18?75:font>=14?45:20;
 var timeScore=talk>=3&&talk<=6?100:talk<3?60:Math.max(30,100-(talk-6)*12);
 var total=Math.round(structScore*0.3+evScore*0.25+readScore*0.15+timeScore*0.15+demo*0.15);
 bars([["結構",structScore,"#c75b26"],["證據",evScore,"#b8860b"],["可讀性",readScore,"#3f7d5a"],
  ["時間掌控",timeScore,"#2f6f8f"],["Demo 可靠",demo,"#7a4a8c"]],100," 分");
 metrics([["展示總分",total+" / 100"],["最弱項目",
  [["結構",structScore],["證據",evScore],["可讀性",readScore],["時間",timeScore],["Demo",demo]].sort(function(a,b){return a[1]-b[1]})[0][0]],
  ["預估聽眾理解度",fmt(total*0.92,0)+" %"]]);
 verdict(font<18?"字體 "+font+"pt 太小，站在一公尺外看不清——展示板是給遠處的人看的。":
  ev<2?"證據不足：沒有量測數據，結論只是感覺。補一張圖表勝過十句形容詞。":
  demo<60?"demo 成功率只有 "+demo+"%，準備備案影片，現場翻車也能講下去。":
  "結構、證據、可讀性都到位。最後練一次計時，準時結束也是專業。",total<55?"warn":"");
}
""")

# ---------- 圖示（自畫 inline SVG，依分類） ----------
def _svg(paths):
    return ('<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.5" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+paths+'</svg>')
ICONS={
 "mech":_svg('<circle cx="22" cy="24" r="10"/><circle cx="44" cy="42" r="13"/><circle cx="22" cy="24" r="3" fill="currentColor"/><circle cx="44" cy="42" r="3" fill="currentColor"/><path d="M22 10v6M22 32v6M8 24h6M30 24h4M44 25v5M44 54v5M27 42h5M56 42h4"/>'),
 "circuit":_svg('<path d="M14 32h10l4-12 8 24 4-12h10"/><circle cx="12" cy="32" r="3" fill="currentColor"/><circle cx="52" cy="32" r="3" fill="currentColor"/>'),
 "control":_svg('<circle cx="32" cy="32" r="6"/><path d="M32 14a18 18 0 0 1 13 13M32 50a18 18 0 0 1-13-13M19 19a18 18 0 0 0 0 26M45 45a18 18 0 0 0 0-26"/>'),
 "make":_svg('<path d="M14 50 42 14l8 8-28 28H14z"/><path d="M36 20l8 8M14 42l8 8"/>'),
 "product":_svg('<circle cx="32" cy="20" r="9"/><path d="M14 54c3-11 10-16 18-16s15 5 18 16"/>'),
 "project":_svg('<path d="M32 10l6 13 14 2-10 10 2 14-12-7-12 7 2-14L12 25l14-2z"/>'),
 "wear":_svg('<path d="M22 12h20l8 12-8 4v24H22V28l-8-4z"/><circle cx="32" cy="38" r="5"/>'),
 "paper":_svg('<path d="M16 8h24l10 12v36H16z"/><path d="M40 8v12h10M23 32h18M23 42h18"/>'),
 "game":_svg('<rect x="10" y="18" width="44" height="30" rx="14"/><path d="M22 28v10M17 33h10"/><circle cx="42" cy="29" r="2.5" fill="currentColor"/><circle cx="48" cy="37" r="2.5" fill="currentColor"/>'),
 "home":_svg('<path d="M12 30 32 12l20 18"/><path d="M18 27v25h28V27"/><path d="M27 52V40h10v12"/>'),
 "outdoor":_svg('<circle cx="20" cy="44" r="10"/><circle cx="46" cy="44" r="10"/><path d="M20 44 30 26h10l6 18M30 26 42 44M24 20h9l-3 6"/>'),
 "music":_svg('<path d="M24 46V16l24-5v28"/><circle cx="18" cy="47" r="7"/><circle cx="42" cy="40" r="7"/>'),
}
SLUG_ICONS={
 "four-bar-linkage":_svg('<path d="M12 48h40M16 48l6-18 22-10 4 28"/><circle cx="16" cy="48" r="3.5" fill="currentColor"/><circle cx="22" cy="30" r="3.5" fill="currentColor"/><circle cx="44" cy="20" r="3.5" fill="currentColor"/><circle cx="48" cy="48" r="3.5" fill="currentColor"/>'),
 "cam-follower":_svg('<ellipse cx="28" cy="38" rx="14" ry="18" transform="rotate(-20 28 38)"/><circle cx="28" cy="42" r="3.5" fill="currentColor"/><path d="M40 10v16M36 16h8"/>'),
 "pulley-system":_svg('<path d="M16 12h32M32 12v8"/><circle cx="32" cy="28" r="9"/><path d="M23 28v20M41 28v16M36 44h10v10H36z"/>'),
 "spring-launcher":_svg('<path d="M12 46l8-8 6 6 6-10 6 6 8-12"/><path d="M44 20l10-6-4 10"/>'),
 "truss-load":_svg('<path d="M10 48h44L32 16z"/><path d="M21 32h22M21 32l11 16 11-16"/>'),
 "led-resistor":_svg('<path d="M24 38V24a8 8 0 0 1 16 0v14z"/><path d="M20 38h24M27 38v14M37 38v14M32 10v4M16 18l3 3M48 18l-3 3"/>'),
 "series-parallel":_svg('<path d="M12 32h10M42 32h10M22 20h20v24H22z"/><circle cx="32" cy="20" r="4" fill="currentColor"/><circle cx="32" cy="44" r="4" fill="currentColor"/>'),
 "pwm-dimming":_svg('<path d="M10 42h8V22h10v20h8V22h10v20h8"/>'),
 "battery-runtime":_svg('<rect x="16" y="16" width="32" height="38" rx="4"/><path d="M26 16v-5h12v5M24 34h16M32 26v16"/>'),
 "short-circuit-protection":_svg('<path d="M34 10 20 34h12l-2 20 14-24H32z"/>'),
 "threshold-hysteresis":_svg('<path d="M14 44h16V20h20M14 20h6M44 44h6"/><path d="M22 20h14v24H22z" stroke-dasharray="4 3"/>'),
 "pid-control":_svg('<path d="M10 48h44M10 24h44" stroke-dasharray="4 4"/><path d="M10 46c8-28 16-28 24-22s12 2 20 0"/>'),
 "servo-angle":_svg('<rect x="16" y="28" width="32" height="22" rx="4"/><circle cx="32" cy="28" r="6"/><path d="M32 28 46 14"/>'),
 "h-bridge-motor":_svg('<path d="M18 14v36M46 14v36M18 32h28"/><circle cx="32" cy="32" r="7" fill="var(--card)"/>'),
 "open-vs-closed-loop":_svg('<path d="M14 26h32l-5-5M50 38H18l5 5"/>'),
 "laser-kerf":_svg('<path d="M32 10v24M24 44l8-10 8 10"/><path d="M12 46h14v6H12zM38 46h14v6H38z"/>'),
 "print-orientation":_svg('<path d="M16 48h32M20 40h24M24 32h16M28 24h8M32 12l-5 8h10z"/>'),
 "material-selection":_svg('<path d="M12 26h40v8H12z"/><path d="M18 34v14M46 34v14M32 14v10"/>'),
 "box-net-design":_svg('<path d="M24 12h16v40H24zM10 24h44v16H10z"/>'),
 "bom-cost":_svg('<path d="M16 14h32v36H16zM22 24h20M22 33h14M22 42h18"/>'),
 "accessible-switch":_svg('<rect x="14" y="20" width="36" height="24" rx="12"/><circle cx="40" cy="32" r="7" fill="currentColor"/>'),
 "poka-yoke":_svg('<path d="M14 22h16v20H14zM36 22h14v8h-6v12h-8z"/>'),
 "prototype-ab":_svg('<path d="M14 44 22 20l8 24M16 37h12M38 20v24M38 20h7a5 5 0 0 1 0 10h-7m0 0h8a5 5 0 0 1 0 14h-8"/>'),
 "user-testing":_svg('<circle cx="28" cy="28" r="12"/><path d="M37 37l13 13"/>'),
 "repairable-design":_svg('<path d="M42 14a10 10 0 0 0-12 12L16 40l8 8 14-14a10 10 0 0 0 12-12l-6 6-4-4z"/>'),
 "desktop-car":_svg('<path d="M12 38h40l-5-12H20z"/><circle cx="22" cy="42" r="6"/><circle cx="44" cy="42" r="6"/>'),
 "auto-watering":_svg('<path d="M32 14c-8 12-14 19-14 26a14 14 0 0 0 28 0c0-7-6-14-14-26z"/>'),
 "bridge-budget":_svg('<path d="M10 42h44M16 42a16 16 0 0 1 32 0M24 42v-8M32 42v-14M40 42v-8"/>'),
 "tiny-house-energy":_svg('<path d="M12 32 32 14l20 18M18 28v22h28V28"/><path d="M33 26l-5 10h6l-3 10 8-12h-6z"/>'),
 "scrap-reuse":_svg('<path d="M22 18h20l-4-6M46 34l-10 16H24M14 36l8-14"/>'),
 "project-showcase":_svg('<rect x="12" y="14" width="40" height="28" rx="3"/><path d="M32 42v10M22 52h20M22 28l7 7 13-13"/>'),
 # 24 projects
 "glow-backpack":_svg('<rect x="18" y="18" width="28" height="34" rx="8"/><path d="M25 18v-4a7 7 0 0 1 14 0v4M24 34h16"/><circle cx="32" cy="43" r="3" fill="currentColor"/><path d="M12 28l3 2M49 30l3-2"/>'),
 "led-denim-jacket":_svg('<path d="M22 12h20l8 12-7 4v24H21V28l-7-4z"/><circle cx="28" cy="28" r="2" fill="currentColor"/><circle cx="36" cy="34" r="2" fill="currentColor"/><circle cx="29" cy="42" r="2" fill="currentColor"/><path d="M28 28l8 6-7 8"/>'),
 "heartbeat-bracelet":_svg('<rect x="12" y="22" width="40" height="20" rx="10"/><path d="M18 32h7l3-7 5 14 3-7h10"/>'),
 "color-umbrella":_svg('<path d="M12 32a20 20 0 0 1 40 0z"/><path d="M32 32v18a4 4 0 0 1-8 0"/><path d="M20 12v4M44 12v4M32 8v4"/>'),
 "cardboard-spaceship-panel":_svg('<rect x="10" y="16" width="44" height="32" rx="4"/><circle cx="22" cy="28" r="5"/><path d="M22 28l3-3M35 24v8M43 24v8M18 40h28"/>'),
 "cardboard-guitar":_svg('<path d="M26 12v18M23 12h6"/><circle cx="32" cy="40" r="12"/><circle cx="32" cy="40" r="4" fill="currentColor"/>'),
 "sensor-paper-lantern":_svg('<path d="M32 8v6M22 14h20"/><ellipse cx="32" cy="32" rx="14" ry="16"/><path d="M24 50h16M32 24v16"/>'),
 "cardboard-robot-costume":_svg('<rect x="16" y="18" width="32" height="28" rx="4"/><path d="M32 10v8M23 30h6M35 30h6M24 39h16"/><circle cx="32" cy="9" r="2" fill="currentColor"/>'),
 "scare-candy-box":_svg('<rect x="14" y="30" width="36" height="20" rx="3"/><path d="M14 30l10-14 26 4"/><circle cx="34" cy="24" r="3" fill="currentColor"/><path d="M44 12l4-4M50 18h5"/>'),
 "useless-machine":_svg('<rect x="14" y="30" width="36" height="20" rx="3"/><path d="M40 30v-8M24 30c0-10 10-14 14-8"/>'),
 "rube-goldberg":_svg('<path d="M10 16l22 10M24 34l24 10M48 48v6"/><circle cx="16" cy="14" r="4" fill="currentColor"/><path d="M36 44l4-8M44 48l4-8"/>'),
 "pinball-scorer":_svg('<path d="M16 52V28a16 16 0 0 1 32 0v24"/><circle cx="32" cy="26" r="4" fill="currentColor"/><path d="M20 46l9 4M44 46l-9 4"/>'),
 "talking-plant":_svg('<path d="M24 38h16l-3 14H27zM32 38V24"/><path d="M32 28c-6 0-10-4-10-9 5 0 9 3 10 9zM32 26c6 0 10-4 10-9-5 0-9 3-10 9z"/><path d="M44 14h10v8h-6l-4 3z"/>'),
 "pet-feeder":_svg('<path d="M18 12h28l-6 18H24zM20 48a12 8 0 0 0 24 0z"/><circle cx="30" cy="38" r="2" fill="currentColor"/><circle cx="35" cy="41" r="2" fill="currentColor"/>'),
 "key-finder":_svg('<circle cx="22" cy="32" r="8"/><path d="M30 32h18M42 32v7M48 32v5M18 16a18 18 0 0 1 20 0"/>'),
 "fridge-alarm":_svg('<rect x="18" y="12" width="24" height="40" rx="3"/><path d="M18 28h24M46 20l6-3M46 28h6M46 36l6 3"/>'),
 "solar-car":_svg('<path d="M12 40h40l-4-10H20z"/><circle cx="22" cy="44" r="5"/><circle cx="44" cy="44" r="5"/><circle cx="48" cy="16" r="5"/><path d="M22 24l12-6 8 6"/>'),
 "wind-lantern":_svg('<path d="M32 26v24M32 26l-10-8M32 26l12-4M32 26l-2 13"/><circle cx="32" cy="26" r="3" fill="currentColor"/><rect x="24" y="44" width="16" height="8"/>'),
 "paper-plane-launcher":_svg('<path d="M10 44h36M14 34l38-16-14 22-8-6z"/>'),
 "bike-signal-vest":_svg('<path d="M20 12h24l6 12v28H14V24z"/><path d="M25 32h14M34 27l5 5-5 5"/>'),
 "fruit-piano":_svg('<path d="M16 42c6 6 18 4 24-4 4-5 6-12 4-18"/><path d="M20 14h28v14H20zM29 14v14M38 14v14"/>'),
 "light-harp":_svg('<path d="M14 48h36M18 48V18l28-6v36"/><path d="M26 16v32M34 14v34M41 13v35"/>'),
 "drum-pad":_svg('<ellipse cx="32" cy="38" rx="18" ry="8"/><path d="M14 38v10c0 4 8 8 18 8s18-4 18-8V38M16 14l14 14M48 14L34 28"/>'),
 "voice-lamp":_svg('<path d="M22 48h20M32 48V34M20 28l6-12h12l6 12z"/><path d="M48 16a10 10 0 0 1 0 14"/>'),
}
def get_icon(slug,cat): return SLUG_ICONS.get(slug,ICONS[cat])

# ---------- 天馬行空專題牆（原創，台灣教室版；分類靈感來自 MAKE: Magazine） ----------
# 靈感連結經 browser.search 查證：wearables / paper-crafts / fun-games / home / music 分類頁存在；
# 戶外移動查無確切分類頁，依規則連 MAKE: 首頁並註明靈感來源。
PCATS=[
 ("wear","穿戴服裝","#c2410c","https://makezine.com/projects?_sft_category=wearables"),
 ("paper","道具紙藝","#a16207","https://makezine.com/projects?_sft_category=paper-crafts"),
 ("game","好玩遊戲","#b91c1c","https://makezine.com/projects?_sft_category=fun-games"),
 ("home","家裡小幫手","#0f766e","https://makezine.com/projects?_sft_category=home"),
 ("outdoor","戶外移動","#0369a1","https://makezine.com/"),
 ("music","音樂互動","#6d28d9","https://makezine.com/category/craft/?post_type=projects&category_name=music"),
]
PCATNAME={c[0]:c[1] for c in PCATS}; PCATCOLOR={c[0]:c[2] for c in PCATS}; PCATLINK={c[0]:c[3] for c in PCATS}
PROJECTS=[]
def proj(**kw): PROJECTS.append(kw)

proj(slug="glow-backpack",cat="wear",title="發光書包",sell="手動開關裝飾原型：先分型、算限流再動手做。",
 why="低壓裝飾原型好入門，先分清散裝 LED 或燈條，再做紙上試算與教師複核。",diff="入門",budget="NT$150–350",time="1–2 小時",
 labs=["led-resistor","series-parallel","battery-runtime"],
 mat=["舊書包（不用買新的）","方案 A：散裝 LED（附料號）＋ 對應限流電阻／方案 B：市售低壓 LED 燈條（光華商場／蝦皮）","電池盒（確認串聯顆數）＋ 手動開關（五金行）","絕緣固定線材、針線（文具店）"],
 steps=["先在紙上畫燈的位置，避開肩帶受力處","LED 串電阻接電池盒，先在桌上點亮測試","把燈縫或用魔鬼氈固定在書包外側，線走內襯","電池盒放側袋，開關露出來方便按","暗處拍照檢查亮度，調整燈距"],
 safe="電池盒要防水套袋；線不要勒住脖子肩帶；下雨天先關電。",
 variants=["加光敏電阻，天黑自動亮","換成方向箭頭燈，轉彎前手動切換"])
proj(slug="led-denim-jacket",cat="wear",title="LED 牛仔外套",sell="背後一整片星空，派對全場焦點。",
 why="牛仔布夠厚好縫，燈點陣列排出來超有科技感。",diff="進階",budget="NT$400–900",time="3–5 小時",
 labs=["led-resistor","pwm-dimming","bom-cost"],
 mat=["舊牛仔外套","可剪 LED 燈條 5V（蝦皮）","USB 行動電源（家裡現有）","魔鬼氈、針線（文具店）"],
 steps=["在背後用粉筆畫圖案與走線","燈條先接行動電源測試每段都亮","沿圖案縫固定，轉彎處留鬆一點","電源線從內側口袋穿出接行動電源","穿上走動測試，確認不拉扯"],
 safe="燈條剪裁點要看標示；行動電源不要壓在口袋受力處；洗外套前先拆燈。",
 variants=["加 PWM 控制器做呼吸燈","只做袖口一圈，低調版"])
proj(slug="heartbeat-bracelet",cat="wear",title="心跳燈手環",sell="LED 跟著你的脈搏一起閃。",
 why="把身體訊號變成光，第一次看到會哇一聲。",diff="進階",budget="NT$350–800",time="2–3 小時",
 labs=["voltage-divider-sensor","threshold-hysteresis","led-resistor"],
 mat=["脈搏感測模組（蝦皮／光華商場）","Arduino Nano 或 micro:bit（學校借用可）","LED＋電阻、魔鬼氈手環帶（文具店）"],
 steps=["感測器貼指尖，先在序列埠看到波形","設定門檻，波峰時點亮 LED","加遲滯避免一跳一跳亂閃","全部縮進手環，電池固定好","跑跳前後各測一次心率變化"],
 safe="這是教學玩具不是醫療器材，讀值不能當健康判斷；皮膚過敏就停戴。",
 variants=["心率太快時換顏色提醒休息","兩人手環互傳心跳（藍牙版）"])
proj(slug="color-umbrella",cat="wear",title="變色雨傘",sell="雨越大，傘面顏色越繽紛。",
 why="下雨天最無聊，傘亮起來整條街都看你。",diff="入門",budget="NT$200–450",time="1.5–2.5 小時",
 labs=["led-resistor","battery-runtime","short-circuit-protection"],
 mat=["透明雨傘（便利商店／五金行）","防水 LED 燈串（蝦皮）","電池盒＋夾鏈袋防水","束線帶（五金行）"],
 steps=["燈串沿傘骨繞，避開開合關節","電池盒夾鏈袋密封，綁在傘柄","開合十次確認不卡線","淋浴間模擬小雨測試防水"],
 safe="電路不防水就不要淋雨用；雷雨天不要在空曠處撐傘玩燈。",
 variants=["雨滴感測器自動開燈","傘面貼反光貼紙雙保險"])
proj(slug="cardboard-spaceship-panel",cat="paper",title="紙箱太空艙控制面板",sell="大紙箱＋一堆開關，假裝發射火箭。",
 why="按鈕、燈、蜂鳴器全上，角色扮演玩不膩。",diff="入門",budget="NT$100–300",time="2–3 小時",
 labs=["series-parallel","box-net-design","project-showcase"],
 mat=["大紙箱（超商／回收）","LED、開關、蜂鳴器（光華商場）","電池盒、鋁箔紙（五金行）","彩色筆、膠帶（文具店）"],
 steps=["紙箱開窗當駕駛艙，邊緣貼膠帶防割","面板挖孔裝開關與 LED","每顆開關控制一顆燈或蜂鳴器","畫儀表與標籤，寫發射倒數流程","全班輪流當太空人測試"],
 safe="紙箱邊緣割手先包邊；不要把頭卡進小開口；蜂鳴器不要貼耳朵。",
 variants=["加倒數計時顯示器","兩人座艙：駕駛＋副駕駛分工"])
proj(slug="cardboard-guitar",cat="paper",title="紙板吉他",sell="橡皮筋就是弦，真的能彈出音階。",
 why="便宜到不行，卻能學弦長與音高。",diff="入門",budget="NT$50–150",time="1 小時",
 labs=["material-selection","box-net-design","prototype-ab"],
 mat=["厚紙板（回收紙箱）","橡皮筋不同粗細（文具店）","冰棒棍、熱熔膠（文具店）"],
 steps=["紙板剪吉他外形，中間挖音孔","琴橋用冰棒棍墊高，橡皮筋拉成弦","量弦長，貼音階位置貼紙","錄音比較不同粗細橡皮筋音高"],
 safe="橡皮筋拉太緊會彈臉，拉的時候臉不要正對；熱熔膠小心燙。",
 variants=["加壓電片接喇叭變電吉他","做成烏克麗麗尺寸給低年級"])
proj(slug="sensor-paper-lantern",cat="paper",title="感應紙燈籠",sell="手靠近，燈籠自己亮起來。",
 why="元宵提燈升級版，感測器藏在紙裡超神祕。",diff="進階",budget="NT$250–550",time="2 小時",
 labs=["ultrasonic-blind-zone","voltage-divider-sensor","pwm-dimming"],
 mat=["紙燈籠或描圖紙（文具店）","超音波或紅外線感測模組（蝦皮）","LED 燈串、電池盒"],
 steps=["燈籠骨架先組好，預留感測器小窗","感測器朝外，手靠近觸發亮燈","PWM 做漸亮漸暗，不要瞬間全亮","提著走動測試誤觸發距離"],
 safe="紙燈籠只用 LED，絕對不要放蠟燭；電池不要貼紙面發熱處。",
 variants=["吹氣感測變色","一排燈籠接力亮起"])
proj(slug="cardboard-robot-costume",cat="paper",title="紙箱機器人裝",sell="穿上紙箱，你就是機器人。",
 why="萬聖節、成果展都用得上，關節怎麼做最有學問。",diff="入門",budget="NT$100–250",time="2–4 小時",
 labs=["ergonomics-size","box-net-design","scrap-reuse"],
 mat=["大小紙箱各一（回收）","鋁箔紙、瓶蓋（家裡）","鬆緊帶、膠帶（文具店）"],
 steps=["量身高胸圍，紙箱開頭手洞","邊緣包膠帶，內側加鬆緊帶固定","瓶蓋當旋鈕、鋁箔當裝飾","走路、坐下、舉手測試活動範圍","拍照記錄，修太卡的地方"],
 safe="視線孔要夠大；不要穿著上下樓梯；天熱注意通風補水。",
 variants=["胸口加 LED 心臟燈","手臂紙筒關節可彎曲版"])
proj(slug="scare-candy-box",cat="game",title="嚇人糖果盒",sell="伸手拿糖，盒子突然跳起來嚇你。",
 why="惡作劇的快樂，加上機構觸發的成就感。",diff="進階",budget="NT$200–450",time="2–3 小時",
 labs=["spring-launcher","threshold-hysteresis","poka-yoke"],
 mat=["餅乾盒或紙盒（家裡）","彈簧或橡皮筋（五金行）","布偶或紙板鬼臉、糖果"],
 steps=["盒蓋用彈簧頂住，卡榫扣住","伸手壓到踏板或拉線就釋放卡榫","布偶彈出高度先用軟物測試","調整嚇人程度，不要太暴力"],
 safe="只嚇願意玩的人；彈出物用軟的；不要對心臟不好或很小的孩子用。",
 variants=["光感測觸發版","嚇人後自動播音效"])
proj(slug="useless-machine",cat="game",title="無用機器",sell="你開開關，它伸手把自己關掉。",
 why="完全沒用，但每個人都會玩十次。",diff="進階",budget="NT$300–650",time="2–3 小時",
 labs=["servo-angle","h-bridge-motor","open-vs-closed-loop"],
 mat=["小木盒或紙盒","伺服馬達 SG90（蝦皮／光華商場）","撥動開關、Arduino 或 micro:bit"],
 steps=["開關裝盒面，伺服藏盒內","程式：偵測開關開啟就轉臂撥回去","調整角度與速度，慢一點更欠揍","盒子裝飾成小怪獸"],
 safe="伺服堵轉會發熱，角度不要硬頂；手指不要伸進盒內夾點。",
 variants=["兩顆開關，機器更忙","關掉前先探頭看你一眼"])
proj(slug="rube-goldberg",cat="game",title="魯布戈德堡連鎖裝置",sell="彈珠滾、骨牌倒、最後成功倒一杯水。",
 why="失敗一百次，成功一次全班尖叫。",diff="挑戰",budget="NT$100–400",time="4–8 小時",
 labs=["four-bar-linkage","pulley-system","prototype-ab"],
 mat=["彈珠、骨牌或積木（文具店）","紙板軌道、冰棒棍、繩子","回收瓶罐、漏斗（五金行）"],
 steps=["先定最後動作，倒著設計每一步","每段機關分開測試到穩定","串起來，失敗點加導引牆","錄影記錄成功全程"],
 safe="不要用玻璃瓶當落下物；高處機關固定好防倒塌砸人。",
 variants=["全班接力，一人負責一段","限時挑戰：材料只能用回收物"])
proj(slug="pinball-scorer",cat="game",title="彈珠台計分器",sell="彈珠打中靶心，螢幕自動加分。",
 why="夜市彈珠台自己做，計分最有成就感。",diff="進階",budget="NT$350–750",time="3–4 小時",
 labs=["spring-launcher","threshold-hysteresis","user-testing"],
 mat=["木板或厚紙板斜台","彈簧發射器、彈珠（五金行）","微動開關或光感測、七段顯示（光華商場）"],
 steps=["斜台與擋牆先做，彈珠滾順暢","靶區裝感測器，不同區不同分","顯示器計分，歸零按鈕","邀同學試玩，調整難度"],
 safe="彈珠不要對人彈射；小零件防幼兒誤食，收好。",
 variants=["雙人對戰計分","連續命中加倍分"])
proj(slug="talking-plant",cat="home",title="會說話的植物",sell="土太乾，盆栽開口提醒你澆水。",
 why="植物不會說話，那就幫它裝一張嘴。",diff="進階",budget="NT$300–700",time="2–3 小時",
 labs=["auto-watering","voltage-divider-sensor","threshold-hysteresis"],
 mat=["盆栽（花市）","土壤濕度感測模組（蝦皮）","蜂鳴器或語音模組、Arduino"],
 steps=["感測器插土裡，記錄乾濕讀值","設定門檻，太乾就發聲提醒","遲滯避免剛澆水還一直叫","觀察一週，調整門檻"],
 safe="感測器金屬片久了會鏽，定期檢查；水不要淋到電路板。",
 variants=["加 LED 表情臉","自動澆水進階版"])
proj(slug="pet-feeder",cat="home",title="寵物自動餵食器",sell="時間到，飼料自己掉下來。",
 why="出門一天不用擔心毛孩餓肚子。",diff="挑戰",budget="NT$500–1,200",time="4–6 小時",
 labs=["servo-angle","bom-cost","repairable-design"],
 mat=["大寶特瓶或密封罐（家裡）","伺服馬達、Arduino（蝦皮）","紙板或壓克力做閘門"],
 steps=["瓶身倒置，底部做旋轉閘門","伺服定時開閘，量每次出料克數","卡料測試：大顆飼料會不會堵","連續跑三天記錄可靠性"],
 safe="這是輔助裝置，不能取代照顧；出遠門仍要有人查看寵物；飼料防潮防蟻。",
 variants=["按鈕手動加餐","餘量不足亮燈提醒"])
proj(slug="key-finder",cat="home",title="鑰匙遺失提醒器",sell="鑰匙離你太遠，蜂鳴器就叫。",
 why="全家最常找的東西就是鑰匙。",diff="進階",budget="NT$350–800",time="2–3 小時",
 labs=["battery-runtime","voltage-divider-sensor","accessible-switch"],
 mat=["藍牙模組或無線門鈴改裝（蝦皮）","蜂鳴器、鈕扣電池盒","鑰匙圈外殼（文具店）"],
 steps=["發射端掛鑰匙，接收端放玄關","測試不同距離訊號強度","太遠或按鈕尋找時蜂鳴","外殼做小做輕，電池好換"],
 safe="鈕扣電池防幼兒誤食，蓋子要鎖緊；不要改裝市電門鈴電路。",
 variants=["手機藍牙尋找版","錢包、遙控器通用版"])
proj(slug="fridge-alarm",cat="home",title="冰箱門警報",sell="門沒關好，三十秒後提醒你。",
 why="省電又救食物，爸媽會誇你。",diff="入門",budget="NT$150–400",time="1–2 小時",
 labs=["threshold-hysteresis","short-circuit-protection","poka-yoke"],
 mat=["磁簧開關＋磁鐵（光華商場／蝦皮）","蜂鳴器、電池盒","魔鬼氈固定（文具店）"],
 steps=["磁簧開關貼門框，磁鐵貼門上","門開超過設定秒數才叫","短暫開門拿東西不誤報","音量調到聽得到但不刺耳"],
 safe="不要鑽冰箱門，用黏貼固定；蜂鳴器不要貼耳測試。",
 variants=["加 LED 閃爍給聽障家人","記錄開門次數統計"])
proj(slug="solar-car",cat="outdoor",title="太陽能小車",sell="曬太陽就會跑，陰天就罷工。",
 why="能源轉換看得見，跑起來超療癒。",diff="入門",budget="NT$250–600",time="2 小時",
 labs=["desktop-car","gear-ratio-torque","tiny-house-energy"],
 mat=["太陽能板小片（蝦皮／光華商場）","直流小馬達、瓶蓋輪子","紙板車身、竹籤車軸"],
 steps=["車身輕量化，輪子對齊","馬達接太陽能板，測正午電壓","齒輪減速或直驅比較速度","戶外賽道計時比賽"],
 safe="太陽能板邊角利，包邊；戶外注意防曬補水，不要在馬路玩。",
 variants=["加電容儲能衝刺","可調角度追日版"])
proj(slug="wind-lantern",cat="outdoor",title="風力小屋燈",sell="風吹葉片轉，晚上小屋亮燈。",
 why="陽台小屋自己發電，浪漫又學能源。",diff="進階",budget="NT$300–700",time="3 小時",
 labs=["tiny-house-energy","battery-runtime","truss-load"],
 mat=["紙板或木片小屋","小馬達當發電機、風扇葉片（蝦皮）","LED、充電電池"],
 steps=["葉片裝馬達軸，風吹測電壓","整流後充電池，晚上點 LED","小屋結構防風固定","記錄有風無風亮燈時間"],
 safe="只用低壓小馬達發電，不要接市電；陽台固定防掉落砸人。",
 variants=["太陽能＋風力雙供電","風速計顯示版"])
proj(slug="paper-plane-launcher",cat="outdoor",title="紙飛機發射器",sell="橡皮筋彈射，紙飛機飛超遠。",
 why="手丟不穩，發射器讓每架飛機公平比賽。",diff="入門",budget="NT$80–200",time="1 小時",
 labs=["spring-launcher","prototype-ab","material-selection"],
 mat=["紙板或木條軌道（五金行）","橡皮筋、迴紋針","A4 紙折飛機（文具店）"],
 steps=["軌道做滑槽，橡皮筋拉力可調","飛機底部加迴紋針勾住","固定拉距，量飛行距離","改飛機翼形再比一次"],
 safe="只朝空曠處發射，不對人；橡皮筋老化就換，避免斷裂彈傷。",
 variants=["雙軌道競賽版","加角度調整台"])
proj(slug="bike-signal-vest",cat="outdoor",title="自行車方向燈背心",sell="背後箭頭亮起，告訴後車你要轉彎。",
 why="騎車安全自己做，帥氣又實用。",diff="進階",budget="NT$300–650",time="2–3 小時",
 labs=["led-resistor","accessible-switch","ergonomics-size"],
 mat=["反光背心（五金行）","LED 燈條、電池盒（蝦皮）","把手開關、魔鬼氈"],
 steps=["箭頭圖案縫在背心背後","開關固定把手，線沿車架走","左右箭頭分開控制測試","夜間空地試騎，請朋友看清楚度"],
 safe="這是輔助警示，不能取代手勢與交通規則；線不要纏進輪子；雨天斷電。",
 variants=["煞車自動亮紅燈","自動感應轉彎（陀螺儀）"])
proj(slug="fruit-piano",cat="music",title="水果鋼琴",sell="摸香蕉就發聲，水果變琴鍵。",
 why="第一次摸水果出聲音，全班都想玩。",diff="入門",budget="NT$200–500",time="1.5 小時",
 labs=["voltage-divider-sensor","accessible-switch","threshold-hysteresis"],
 mat=["香蕉、蘋果等水果（市場）","電容觸控模組或 Makey Makey 類板（蝦皮）","喇叭或電腦"],
 steps=["每顆水果接一條感測線","觸摸觸發不同音高","排成音階，彈小星星","換不同水果比靈敏度"],
 safe="玩過的水果不要吃；手濕先擦乾；只用低壓 USB 供電。",
 variants=["蔬菜鼓組","全班一人一顆水果合奏"])
proj(slug="light-harp",cat="music",title="感光雷射豎琴",sell="手遮住光束，就彈出一個音。",
 why="像電影裡的雷射琴，但我們用安全光源做。",
 diff="挑戰",budget="NT$450–1,000",time="3–5 小時",
 labs=["voltage-divider-sensor","pwm-dimming","threshold-hysteresis"],
 mat=["光敏電阻 x6–8（光華商場）","低功率 LED 光源或弱光束模組（蝦皮，勿買高功率雷射）","Arduino、喇叭、木框（五金行）"],
 steps=["木框上下對齊光源與光敏電阻","每道光束對一個音高","手遮光，讀值變化觸發音符","調門檻避免環境光誤觸","關燈演奏，錄影分享"],
 safe="本設計只用低功率 LED／弱光源加光敏電阻，不用高功率雷射；任何光源都不直視、不照眼睛；若改用雷射模組，必須低功率、固定朝向感測器、教師監督。",
 variants=["八音全音階版","光束變色燈光秀"])
proj(slug="drum-pad",cat="music",title="敲擊鼓墊",sell="敲紙板，喇叭發出真鼓聲。",
 why="不用買鼓，桌子就是你的鼓組。",diff="進階",budget="NT$300–700",time="2–3 小時",
 labs=["voltage-divider-sensor","threshold-hysteresis","user-testing"],
 mat=["壓電片 x4（光華商場／蝦皮）","厚紙板或泡棉墊（文具店）","Arduino、喇叭"],
 steps=["壓電片貼墊子背面","敲擊強度對應音量","四塊墊子不同鼓聲","錄一段節奏給同學猜歌"],
 safe="敲擊不要太用力傷手腕；音量控制，鄰居也要休息。",
 variants=["腳踏大鼓版","燈光跟節奏閃"])
proj(slug="voice-lamp",cat="music",title="聲控檯燈",sell="拍手兩下，檯燈自己開關。",
 why="躺床上不用起身關燈，懶人神器。",diff="進階",budget="NT$300–650",time="2 小時",
 labs=["threshold-hysteresis","pwm-dimming","open-vs-closed-loop"],
 mat=["聲音感測模組（蝦皮）","LED 燈條、Arduino","紙燈罩（文具店）"],
 steps=["感測器讀拍手音量峰值","兩下拍手切換開關，防誤觸","PWM 做漸亮漸暗","測試電視聲會不會誤觸發"],
 safe="只控制低壓 LED 燈，不要改裝市電檯燈電路；要接市電請找專業電工。",
 variants=["吹氣調亮度","說關鍵字開燈（語音模組）"])


# ---------- 產生器 ----------
SISTERS = [("STEAM Playground","https://cavedunissin.github.io/cavedu-steam-playground/"),
 ("Physical AI Playground","https://cavedunissin.github.io/cavedu-physical-ai-playground/"),
 ("AI 素養 Playground","https://cavedunissin.github.io/cavedu-ai-literacy-playground/")]

def esc(s): return html.escape(str(s),quote=True)

def control_html(c):
    if c["kind"]=="range":
        return (f'<div class="ctl"><label for="{c["id"]}">{esc(c["label"])}'
                f'<output id="{c["id"]}-val"></output></label>'
                f'<input type="range" id="{c["id"]}" min="{c["min"]}" max="{c["max"]}" step="{c["step"]}" value="{c["val"]}" data-unit="{esc(c["unit"])}"></div>')
    if c["kind"]=="select":
        opts="".join(f'<option value="{esc(v)}"{" selected" if str(v)==str(c["val"]) else ""}>{esc(t)}</option>' for v,t in c["opts"])
        return f'<div class="ctl"><label for="{c["id"]}">{esc(c["label"])}</label><select id="{c["id"]}">{opts}</select></div>'
    return f'<div class="ctl"><button type="button" id="{c["id"]}">{esc(c["label"])}</button></div>'

def control_desc(c):
    if c["kind"]=="range": return f'「{c["label"]}」滑桿（{c["min"]}–{c["max"]}{c["unit"]}）'
    if c["kind"]=="select": return f'「{c["label"]}」選單（{"／".join(t for _,t in c["opts"])}）'
    return f'「{c["label"]}」按鈕'

def prompt_text(L):
    ctrls="、".join(control_desc(c) for c in L["controls"])
    return (f'我在 CAVEDU Maker Playground 玩「{L["title"]}」這個 lab。'
            f'頁面上有這些控制項：{ctrls}，調整後畫面與量化結果會即時更新。'
            f'學習目標是：{L["goal"]}要打破的誤解是：{L["mis"]}'
            f'請你：(1) 用國中生能懂的話解釋背後原理；(2) 給我一組值得試的控制項數值組合，預測結果並說明為什麼；'
            f'(3) 設計一個真的動手做的延伸專題，列材料與安全注意事項。')

def short_title(t): return t.split("：")[0]

FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23c2410c'/%3E%3Ccircle cx='32' cy='32' r='13' fill='none' stroke='%23fff' stroke-width='5'/%3E%3Ccircle cx='32' cy='32' r='4' fill='%23fde68a'/%3E%3C/svg%3E"
SEARCH_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'

def head_tags(title, desc, css_href):
    return (f'<!DOCTYPE html>\n<html lang="zh-Hant"><head><meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f'<title>{esc(title)}</title>\n'
            f'<meta name="description" content="{esc(desc)}">\n'
            f'<meta property="og:title" content="{esc(title)}">\n'
            f'<meta property="og:description" content="{esc(desc)}">\n'
            f'<meta property="og:type" content="website">\n'
            f'<link rel="icon" type="image/svg+xml" href="{FAVICON}">\n'
            f'<link rel="stylesheet" href="{css_href}"></head><body>\n'
            f'<a class="skip-link" href="#main">跳到主要內容</a>\n')

def header_html(home_href, sisters):
    return (f'<header class="top"><div class="wrap">'
            f'<a class="brand" href="{home_href}"><span class="brand-dot" aria-hidden="true"></span>CAVEDU Maker Playground</a>\n'
            f'<nav aria-label="CAVEDU 系列網站">{sisters}</nav></div></header>\n')

def lab_page(L):
    color=CATCOLOR[L["cat"]]; cat=CATNAME[L["cat"]]
    ctrls="\n".join(control_html(c) for c in L["controls"])
    sisters="".join(f'<a href="{u}">{esc(n)}</a>' for n,u in SISTERS)
    return (head_tags(f"{L['title']}｜CAVEDU Maker Playground", L["goal"], "../assets/lab.css?v=2") +
            header_html("../index.html", sisters) + f"""<main id="main">
<nav class="crumb" aria-label="麵包屑導覽"><a href="../index.html">← 回首頁（全部 labs）</a><a href="../projects.html">天馬行空專題牆 →</a></nav>
<div class="labhero" style="background:linear-gradient(135deg,{color} 0%,#23170e 165%)">
<span class="tag" style="background:rgba(0,0,0,.32)">{esc(cat)}</span>
<h1>{esc(short_title(L['title']))}</h1>
<p>{esc(L['goal'])}</p>
<div class="chips"><span class="chip">建議時間：{esc(L['time'])}</span></div></div>
<div class="mis"><b>先打破誤解：</b>{esc(L['mis'])}</div>
<section class="panel playpanel"><h2 style="margin-top:0">動手調調看</h2>
<p class="hint">{esc(L['hint'])}</p>
<div class="controls">{ctrls}</div>
<canvas id="cv" width="720" height="360" aria-label="模擬畫面"></canvas>
<div class="metrics" id="out"></div>
<div class="verdict" id="verdict"></div></section>
<div class="takeaway">核心重點：{esc(L['close'])}</div>
<details class="fold"><summary>教師提問</summary><p>{esc(L['q'])}</p></details>
<details class="fold"><summary>用 AI 延伸學習（複製 Prompt）</summary>
<pre class="prompt" id="prompttext">{esc(prompt_text(L))}</pre>
<button class="copybtn" id="copyprompt" type="button">複製 Prompt</button></details>
<div class="smallcards">
<section class="smallcard"><h3>真的要做：材料</h3><p>{esc(L['mat'])}</p></section>
<section class="smallcard"><h3>安全提醒</h3><p>{esc(L['safe'])}</p></section>
</div>
<p class="crumb"><a href="../index.html">← 回首頁看其他 labs</a></p>
<footer>CAVEDU Maker Playground｜設計得出來、做得出來、用得久、修得好。純瀏覽器模擬，離線可跑。</footer>
</main>
<script src="../assets/lab.js"></script>
<script>{L['js']}</script>
</body></html>
""")

def index_page():
    data=[{"idx":f"LAB {i+1:02d}","slug":L["slug"],"title":short_title(L["title"]),"full":L["title"],"cat":L["cat"],
           "catName":CATNAME[L["cat"]],"color":CATCOLOR[L["cat"]],"goal":L["goal"],"time":L["time"],
           "icon":get_icon(L["slug"],L["cat"])} for i,L in enumerate(LABS)]
    cats=[{"id":c[0],"name":c[1],"color":c[2]} for c in CATS]
    sisters="".join(f'<a href="{u}">{esc(n)}</a>' for n,u in SISTERS)
    return (head_tags("CAVEDU Maker Playground｜設計、製造、產品、永續",
                      "36 個互動式 Maker 模擬實驗室與 24 個台灣教室版動手做專題，涵蓋機構、電路、感測控制、設計製造與永續。",
                      "assets/lab.css?v=2") +
            header_html("index.html", sisters) + f"""<main id="main">
<section class="hero">
<div class="kicker">CAVEDU MAKER PLAYGROUND</div>
<h1>東西怎麼設計、做得出來、用得久、修得好？</h1>
<p class="one">先在瀏覽器裡調參數看結果，再真的動手做。</p>
<div class="bignums">
<div class="bignum"><b id="stat-total">–</b><span>互動 labs</span><small>機構・電路・控制・製造</small></div>
<div class="bignum"><b>{len(PROJECTS)}</b><span>天馬行空專題</span><small>穿戴・紙藝・遊戲・音樂</small></div>
<div class="bignum"><b id="stat-cats">–</b><span>主題分類</span><small>國小高年級以上</small></div>
</div></section>
<a class="wallentry" href="projects.html">
<div class="big">{len(PROJECTS)}</div>
<div><h2>天馬行空專題牆</h2><p>發光書包、無用機器、水果鋼琴……挑一個真的做，材料台灣都買得到。</p></div>
<span class="go">去逛專題牆 →</span></a>
<div class="section-head">
<h2>互動 labs</h2>
</div>
<div class="toolbar">
<div class="filters" id="filters" role="group" aria-label="分類篩選"></div>
<div class="search-row">
<div class="search-wrap">{SEARCH_SVG}<input id="search" type="search" placeholder="搜尋 lab（例如：齒輪、電池、公差）" aria-label="搜尋 lab"></div>
<div class="count-pill">顯示 <b id="stat-showing">–</b> / <span id="stat-total-inline">{len(LABS)}</span></div>
</div>
</div>
<div class="grid" id="grid"></div>
<div class="empty-box" id="empty" hidden>
<p>找不到符合條件的 lab，試試調整分類或關鍵字。</p>
<button type="button" id="reset-filters">重設篩選條件</button>
</div>
<footer>CAVEDU 四站：STEAM 看自然現象、Physical AI 看機器人系統、AI 素養看 AI 判斷、Maker 看設計製造。純 HTML/CSS/JS，離線可跑，無需帳號。</footer>
</main>
""" + (r'''<script>
var LABS=__DATA__;
var CATS=__CATS__;
var currentCat="all",keyword="";
document.getElementById("stat-total").textContent=LABS.length;
document.getElementById("stat-cats").textContent=CATS.length;
var filtersEl=document.getElementById("filters");
function makeBtn(id,name){var b=document.createElement("button");b.type="button";b.textContent=name;b.dataset.cat=id;
 b.setAttribute("aria-pressed",id===currentCat?"true":"false");
 if(id===currentCat)b.className="on";
 b.addEventListener("click",function(){currentCat=id;render()});filtersEl.appendChild(b)}
makeBtn("all","全部");
CATS.forEach(function(c){makeBtn(c.id,c.name+"（"+LABS.filter(function(l){return l.cat===c.id}).length+"）")});
var searchEl=document.getElementById("search");
searchEl.addEventListener("input",function(e){keyword=e.target.value.trim();render()});
document.getElementById("reset-filters").addEventListener("click",function(){currentCat="all";keyword="";searchEl.value="";render()});
function filterLabs(){return LABS.filter(function(l){
 var okCat=currentCat==="all"||l.cat===currentCat;
 var okKw=!keyword||(l.title+l.full+l.goal+l.catName).toLowerCase().indexOf(keyword.toLowerCase())>=0;
 return okCat&&okKw})}
function render(){
 filtersEl.querySelectorAll("button").forEach(function(b){
  var active=b.dataset.cat===currentCat;
  b.className=active?"on":"";
  b.setAttribute("aria-pressed",active?"true":"false");
 });
 var list=filterLabs();
 document.getElementById("stat-showing").textContent=list.length;
 document.getElementById("empty").hidden=list.length>0;
 document.getElementById("grid").innerHTML=list.map(function(l){
  return '<a class="card" href="labs/'+l.slug+'.html"><div class="cardhead" style="background:'+l.color+'"><span class="card-idx">'+l.idx+'</span><span class="card-meta-top">'+l.time+'</span>'+l.icon+'</div>'+
  '<div class="cardbody"><h3>'+l.title+'</h3><p>'+l.goal+'</p>'+
  '<div class="chips"><span class="chip">'+l.catName+'</span></div></div></a>'}).join("");
}
render();
</script>'''.replace("__DATA__",json.dumps(data,ensure_ascii=False)).replace("__CATS__",json.dumps(cats,ensure_ascii=False))) + """
</body></html>
""")

def projects_page():
    data=[{"idx":f"PROJ {i+1:02d}","slug":P["slug"],"title":P["title"],"cat":P["cat"],"catName":PCATNAME[P["cat"]],
           "color":PCATCOLOR[P["cat"]],"sell":P["sell"],"diff":P["diff"],
           "budget":P["budget"],"time":P["time"],"icon":get_icon(P["slug"],P["cat"])} for i,P in enumerate(PROJECTS)]
    cats=[{"id":c[0],"name":c[1],"color":c[2]} for c in PCATS]
    sisters="".join(f'<a href="{u}">{esc(n)}</a>' for n,u in SISTERS)
    return (head_tags("天馬行空專題牆｜CAVEDU Maker Playground",
                      "24 個原創台灣教室版 Maker 專題，材料在五金行、文具店、蝦皮與光華商場都買得到。",
                      "assets/lab.css?v=2") +
            header_html("index.html", sisters) + f"""<main id="main">
<nav class="crumb" aria-label="麵包屑導覽"><a href="index.html">← 回首頁（{len(LABS)} labs）</a></nav>
<section class="hero">
<div class="kicker">天馬行空專題牆</div>
<h1>挑一個，真的做起來！</h1>
<p class="one">原創台灣教室版專題，材料在五金行、文具店、蝦皮、光華商場都買得到。</p>
<div class="bignums"><div class="bignum"><b id="p-total">–</b><span>個專題</span><small>六大分類，每類 4 個</small></div>
<div class="bignum"><b id="p-showing">–</b><span>目前顯示</span><small>用分類或搜尋挑</small></div></div>
</section>
<div class="section-head">
<h2>精選專題</h2>
</div>
<div class="toolbar">
<div class="filters" id="pfilters" role="group" aria-label="專題分類篩選"></div>
<div class="search-row">
<div class="search-wrap">{SEARCH_SVG}<input id="psearch" type="search" placeholder="搜尋專題（例如：燈、紙箱、音樂）" aria-label="搜尋專題"></div>
<div class="count-pill">顯示 <b id="p-showing-pill">–</b> / <span>{len(PROJECTS)}</span></div>
</div>
</div>
<div class="grid" id="pgrid"></div>
<div class="empty-box" id="pempty" hidden>
<p>找不到符合條件的專題，試試調整分類或關鍵字。</p>
<button type="button" id="preset-filters">重設篩選條件</button>
</div>
<footer>分類靈感來源：MAKE: Magazine（makezine.com）的作品導向分類；專題內容為 CAVEDU 原創台灣教室版，未搬用 MAKE: 圖文。</footer>
</main>
""" + (r'''<script>
var PROJECTS=__DATA__;
var PCATS=__CATS__;
var currentCat="all",keyword="";
document.getElementById("p-total").textContent=PROJECTS.length;
var filtersEl=document.getElementById("pfilters");
function makeBtn(id,name){var b=document.createElement("button");b.type="button";b.textContent=name;b.dataset.cat=id;
 b.setAttribute("aria-pressed",id===currentCat?"true":"false");
 if(id===currentCat)b.className="on";
 b.addEventListener("click",function(){currentCat=id;render()});filtersEl.appendChild(b)}
makeBtn("all","全部");
PCATS.forEach(function(c){makeBtn(c.id,c.name+"（"+PROJECTS.filter(function(p){return p.cat===c.id}).length+"）")});
var psearchEl=document.getElementById("psearch");
psearchEl.addEventListener("input",function(e){keyword=e.target.value.trim();render()});
document.getElementById("preset-filters").addEventListener("click",function(){currentCat="all";keyword="";psearchEl.value="";render()});
function filterProjects(){return PROJECTS.filter(function(p){
 var okCat=currentCat==="all"||p.cat===currentCat;
 var okKw=!keyword||(p.title+p.sell+p.catName).toLowerCase().indexOf(keyword.toLowerCase())>=0;
 return okCat&&okKw})}
function render(){
 filtersEl.querySelectorAll("button").forEach(function(b){
  var active=b.dataset.cat===currentCat;
  b.className=active?"on":"";
  b.setAttribute("aria-pressed",active?"true":"false");
 });
 var list=filterProjects();
 document.getElementById("p-showing").textContent=list.length;
 document.getElementById("p-showing-pill").textContent=list.length;
 document.getElementById("pempty").hidden=list.length>0;
 document.getElementById("pgrid").innerHTML=list.map(function(p){
  return '<a class="card" href="projects/'+p.slug+'.html"><div class="cardhead" style="background:'+p.color+'"><span class="card-idx">'+p.idx+'</span><span class="card-meta-top">'+p.diff+'</span>'+p.icon+'</div>'+
  '<div class="cardbody"><h3>'+p.title+'</h3><p>'+p.sell+'</p>'+
  '<div class="chips"><span class="chip">'+p.catName+'</span>'+
  '<span class="chip">'+p.budget+'</span><span class="chip">'+p.time+'</span></div></div></a>'}).join("");
}
render();
</script>'''.replace("__DATA__",json.dumps(data,ensure_ascii=False)).replace("__CATS__",json.dumps(cats,ensure_ascii=False))) + """
</body></html>
""")

def project_page(P):
    color=PCATCOLOR[P["cat"]]; cat=PCATNAME[P["cat"]]
    sisters="".join(f'<a href="{u}">{esc(n)}</a>' for n,u in SISTERS)
    labmap={L["slug"]:L for L in LABS}
    lablinks="".join(
        f'<a class="card" href="../labs/{s}.html"><div class="cardhead" style="background:{CATCOLOR[labmap[s]["cat"]]}"><span class="card-meta-top">{esc(labmap[s]["time"])}</span>{get_icon(s,labmap[s]["cat"])}</div>'
        f'<div class="cardbody"><h3>{esc(short_title(labmap[s]["title"]))}</h3><p>{esc(labmap[s]["goal"])}</p>'
        f'<div class="chips"><span class="chip">{esc(CATNAME[labmap[s]["cat"]])}</span></div></div></a>'
        for s in P["labs"])
    mat="".join(f"<li>{esc(m)}</li>" for m in P["mat"])
    steps="".join(f"<li>{esc(s)}</li>" for s in P["steps"])
    variants="".join(f"<li>{esc(v)}</li>" for v in P["variants"])
    return (head_tags(f"{P['title']}｜天馬行空專題牆", P["sell"], "../assets/lab.css?v=2") +
            header_html("../index.html", sisters) + f"""<main id="main">
<nav class="crumb" aria-label="麵包屑導覽"><a href="../projects.html">← 回專題牆</a><a href="../index.html">回首頁（{len(LABS)} labs）</a></nav>
<div class="labhero" style="background:linear-gradient(135deg,{color} 0%,#23170e 165%)">
<span class="tag" style="background:rgba(0,0,0,.32)">{esc(cat)}</span>
<h1>{esc(P['title'])}</h1><p>{esc(P['sell'])}</p>
<div class="chips"><span class="chip">難度 {esc(P['diff'])}</span><span class="chip">預算 {esc(P['budget'])}</span><span class="chip">時間 {esc(P['time'])}</span></div></div>
<figure class="proj-figure"><img src="img/{esc(P['slug'])}.webp" alt="{esc(P['title'])}外觀配置示意圖" loading="lazy"><figcaption><span>外觀配置示意圖</span></figcaption></figure>
<section class="panel"><h2 style="margin-top:0">為什麼好玩</h2><p>{esc(P['why'])}</p></section>
<h2>先玩這幾個 lab</h2>
<div class="grid">{lablinks}</div>
<div class="smallcards">
<section class="smallcard"><h3>材料清單（台灣買得到）</h3><ul>{mat}</ul>
<p class="hint">預算 {esc(P['budget'])} 為估計區間，依現有材料與購買通路增減。</p></section>
<section class="smallcard"><h3>安全提醒</h3><p>{esc(P['safe'])}</p></section>
</div>
<section class="panel"><h2 style="margin-top:0">做法大綱</h2><ol class="steps">{steps}</ol></section>
<section class="panel"><h2 style="margin-top:0">變體想法</h2><ul>{variants}</ul></section>
<p class="hint">靈感來源：MAKE: Magazine 的「{esc(cat)}」類作品分類 — <a href="{PCATLINK[P['cat']]}" rel="noopener">{PCATLINK[P['cat']]}</a>。本專題為 CAVEDU 原創台灣教室版，未搬用 MAKE: 圖文。</p>
<p class="crumb"><a href="../projects.html">← 回專題牆看其他專題</a></p>
<footer>CAVEDU Maker Playground 天馬行空專題牆｜先玩 lab，再動手做。</footer>
</main>
</body></html>
""")

def readme():
    lines=["# CAVEDU Maker Playground","",
     "設計得出來、做得出來、用得久、修得好。暖橘／琥珀＋牛皮紙工坊風。",
     f"**{len(LABS)} 個互動 labs**（機構、電路、感測控制、設計製造、產品人因、專題整合，每類 6 個）",
     f"＋ **{len(PROJECTS)} 個天馬行空專題**（穿戴服裝、道具紙藝、好玩遊戲、家裡小幫手、戶外移動、音樂互動，每類 4 個）。",
     "每 lab 至少 2 個真控制項、即時量化回饋、一個要打破的誤解、教師提問、可複製 AI prompt、材料與安全提醒。",
     "專題為原創台灣教室版：賣點、對應 labs、難度／預算 NT$／時間、台灣買得到的材料、做法大綱、安全與變體。",
     "分類靈感來源：MAKE: Magazine（makezine.com）作品導向分類，未搬用其圖文。",
     "對象：國小高年級以上、教師、Maker 入門。純 HTML/CSS/JS、無 build、無 API Key、零外部 CDN，離線可跑。","",
     "四站互連：[STEAM](https://cavedunissin.github.io/cavedu-steam-playground/)｜"
     "[Physical AI](https://cavedunissin.github.io/cavedu-physical-ai-playground/)｜"
     "[AI 素養](https://cavedunissin.github.io/cavedu-ai-literacy-playground/)","",
     "## 本機開啟","","```bash","python3 -m http.server 8000","# 開 http://localhost:8000","```","",
     "重新產生全部靜態檔（資料驅動、產出一致）：`python3 generate.py`","",
     f"## Labs 清單（共 {len(LABS)} 個）",""]
    for cid,cname,_ in CATS:
        lines.append(f"### {cname}");lines.append("")
        for L in LABS:
            if L["cat"]==cid: lines.append(f"- {L['title']} — `labs/{L['slug']}.html`")
        lines.append("")
    lines.append(f"## 天馬行空專題牆（共 {len(PROJECTS)} 個，入口 `projects.html`）");lines.append("")
    for cid,cname,_,link in PCATS:
        lines.append(f"### {cname}（靈感：{link}）");lines.append("")
        for P in PROJECTS:
            if P["cat"]==cid:
                lines.append(f"- {P['title']} — `projects/{P['slug']}.html`（{P['diff']}／{P['budget']}／{P['time']}）")
        lines.append("")
    lines += ["## 結構","","- `index.html`：首頁 Hero 大數字（labs 與專題分開標示）、專題牆入口、lab 分類篩選與搜尋",
              "- `labs/<slug>.html`：每 lab 獨立頁（互動 panel 與大數字 metrics 在前，教師提問／AI prompt 摺疊）",
              "- `projects.html`：專題牆卡片＋分類篩選＋搜尋","- `projects/<slug>.html`：每專題獨立頁",
              "- `assets/lab.css`、`assets/lab.js`：共用樣式與繪圖/控制項 helper",
              "- `generate.py`：產生器（lab／專題資料與計算邏輯都在裡面）",""]
    return "\n".join(lines)

def main():
    import sys
    if "--force" not in sys.argv and os.path.exists(os.path.join(ROOT,"labs","adc-dac.html")):
        raise SystemExit("ABORT: repo contains post-processed files (LAB 37/38, formulabox, MK0 workbenches). Pass --force only if you intend to regenerate from generate.py.")
    assert len(LABS)==36, len(LABS)
    slugs=[L["slug"] for L in LABS]; assert len(set(slugs))==36
    for cid,_,_ in CATS:
        n=sum(1 for L in LABS if L["cat"]==cid); assert n==6,(cid,n)
    for L in LABS: assert len(L["controls"])>=2, L["slug"]
    assert len(PROJECTS)==24, len(PROJECTS)
    pslugs=[P["slug"] for P in PROJECTS]; assert len(set(pslugs))==24
    for cid,_,_,_ in PCATS:
        n=sum(1 for P in PROJECTS if P["cat"]==cid); assert n==4,(cid,n)
    labset=set(slugs)
    for P in PROJECTS:
        assert 2<=len(P["labs"])<=3, P["slug"]
        assert all(x in labset for x in P["labs"]), (P["slug"],P["labs"])
        assert 4<=len(P["steps"])<=6 and len(P["variants"])==2, P["slug"]
    os.makedirs(os.path.join(ROOT,"labs"),exist_ok=True)
    os.makedirs(os.path.join(ROOT,"projects"),exist_ok=True)
    os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
    with open(os.path.join(ROOT,"assets","lab.css"),"w",encoding="utf-8") as f: f.write(CSS)
    with open(os.path.join(ROOT,"assets","lab.js"),"w",encoding="utf-8") as f: f.write(LABJS)
    with open(os.path.join(ROOT,"index.html"),"w",encoding="utf-8") as f: f.write(index_page())
    for L in LABS:
        with open(os.path.join(ROOT,"labs",L["slug"]+".html"),"w",encoding="utf-8") as f: f.write(lab_page(L))
    with open(os.path.join(ROOT,"projects.html"),"w",encoding="utf-8") as f: f.write(projects_page())
    for P in PROJECTS:
        with open(os.path.join(ROOT,"projects",P["slug"]+".html"),"w",encoding="utf-8") as f: f.write(project_page(P))
    with open(os.path.join(ROOT,"README.md"),"w",encoding="utf-8") as f: f.write(readme())
    print(f"generated index + {len(LABS)} labs + projects.html + {len(PROJECTS)} projects + assets + README")

if __name__=="__main__": main()
