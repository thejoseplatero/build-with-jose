#!/usr/bin/env python3
"""Local preview builder for the new /build structure. Draft only.

Writes three self-contained pages:
  build-v2/index.html            /build          front door
  build-v2/system/index.html     /build/system   every kit, real output
  build-v2/workshop/index.html   /build/workshop the January mornings

The token block is copied from brand/tokens.css between the @sync markers,
the same region sync-tokens.py writes. Nothing here is hand-typed :root.

    python3 build-v2/_build.py
    python3 -m http.server 8795   (repo root) then open /build-v2/
"""
import pathlib, re, html as H

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TOK = (ROOT / "brand" / "tokens.css").read_text()
REGION = TOK[TOK.index("/* @sync:start */") + len("/* @sync:start */"): TOK.index("/* @sync:end */")].strip("\n")
TOKENS = ("/* @tokens:start : generated from brand/tokens.css. Do not edit by hand. */\n"
          + REGION + "\n/* @tokens:end */")

LUMA_SAT = "https://luma.com/743dr3f5"
LUMA_SUN = "https://luma.com/txduhxnz"
POST_PRODUCT = "https://loopsandletters.substack.com/p/you-are-the-product-the-interviewer"
POST_NEVER = "https://loopsandletters.substack.com/p/im-the-person-who-never-wrote-back"
SUBSCRIBE = "https://loopsandletters.substack.com/subscribe"
LINKEDIN = "https://www.linkedin.com/in/joseplatero"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Literata:ital,opsz,wght@0,7..72,500;0,7..72,600;0,7..72,700;1,7..72,500'
         '&family=Hanken+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">')

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 11 11' shape-rendering='crispEdges'%3E%3Cg fill='%2315171c'%3E"
           "%3Crect x='1' y='1' width='2' height='2'/%3E%3Crect x='3' y='1' width='2' height='2'/%3E%3Crect x='5' y='1' width='2' height='2'/%3E"
           "%3Crect x='1' y='3' width='2' height='2'/%3E%3Crect x='7' y='3' width='2' height='2'/%3E%3Crect x='1' y='5' width='2' height='2'/%3E"
           "%3Crect x='3' y='5' width='2' height='2'/%3E%3Crect x='5' y='5' width='2' height='2'/%3E%3Crect x='1' y='7' width='2' height='2'/%3E"
           "%3Crect x='7' y='7' width='2' height='2'/%3E%3C/g%3E%3Crect x='7' y='1' width='2' height='2' fill='%23ff4a1c'/%3E%3C/svg%3E")

MARK = ('<svg width="22" height="22" viewBox="0 0 11 11" shape-rendering="crispEdges" aria-hidden="true"><g fill="#15171c">'
        '<rect x="1" y="1" width="2" height="2"/><rect x="3" y="1" width="2" height="2"/><rect x="5" y="1" width="2" height="2"/>'
        '<rect x="1" y="3" width="2" height="2"/><rect x="7" y="3" width="2" height="2"/><rect x="1" y="5" width="2" height="2"/>'
        '<rect x="3" y="5" width="2" height="2"/><rect x="5" y="5" width="2" height="2"/><rect x="1" y="7" width="2" height="2"/>'
        '<rect x="7" y="7" width="2" height="2"/></g><rect x="7" y="1" width="2" height="2" fill="#ff4a1c"/></svg>')

CSS = r"""
*,*::before,*::after{box-sizing:border-box}
html,body{margin:0;padding:0}
html{scroll-behavior:smooth}
body{background:var(--surface);color:var(--ink);font-family:var(--sans);font-size:16.5px;line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:inherit}
img{display:block;max-width:100%}
h1,h2,h3,h4{text-wrap:balance;font-family:var(--serif);font-weight:700;letter-spacing:-0.015em;margin:0}
p{margin:0}
::selection{background:var(--orange);color:#fff}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid var(--orange);outline-offset:3px;border-radius:1px}
.skip{position:absolute;left:-999px;top:8px;background:var(--paper);border:var(--border);padding:8px 12px;z-index:99}
.skip:focus{left:8px}
.wrap{max-width:var(--max);margin:0 auto;padding:0 32px}
@media(max-width:720px){.wrap{padding:0 20px}}
.eyebrow{display:block;font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--accent-text);margin-bottom:14px}
.mono{font-family:var(--mono);font-size:11px;font-weight:600;letter-spacing:.14em;text-transform:uppercase}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;padding:15px 22px;background:var(--orange-deep);color:#fff;border:1.5px solid var(--ink);
  font-family:var(--mono);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;text-decoration:none;box-shadow:var(--shadow);transition:transform .12s ease,box-shadow .12s ease}
.btn:hover{transform:translate(-2px,-2px);box-shadow:var(--shadow-hover)}
.btn:active{transform:translate(2px,2px);box-shadow:2px 2px 0 var(--ink)}
.btn.ghost{background:var(--paper);color:var(--ink)}
.btn.block{width:100%}
.btn::after{content:"\2192";font-family:var(--sans)}
.arrow{font-family:var(--mono);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;text-decoration:none;border-bottom:2px solid var(--orange);padding-bottom:3px}
.arrow:hover{background:var(--orange-soft)}

/* header */
header.top{position:sticky;top:0;z-index:30;background:var(--surface);border-bottom:1px solid var(--ink-10)}
.top-row{display:flex;align-items:center;justify-content:space-between;height:70px;gap:20px}
.brand{display:flex;align-items:center;gap:10px;font-family:var(--mono);font-weight:700;font-size:12px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none}
.brand-mark{width:36px;height:36px;display:grid;place-items:center;border:var(--border);background:var(--surface)}
nav.primary{display:flex;gap:26px}
nav.primary a{font-family:var(--mono);font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;text-decoration:none;padding:8px 2px;border-bottom:2px solid transparent}
nav.primary a:hover,nav.primary a[aria-current="page"]{border-bottom-color:var(--orange)}
@media(max-width:820px){nav.primary{display:none}}
.top .btn{padding:11px 16px;font-size:11px}
.top .btn::after{content:none}

section{padding:88px 0}
@media(max-width:720px){section{padding:64px 0}}
.head{max-width:760px;margin-bottom:44px}
.head h2{font-size:clamp(30px,3.6vw,44px);line-height:1.08}
.head p{margin-top:16px;color:var(--ink-soft);font-size:18px;max-width:var(--max-read)}
.rule{border-top:1.5px solid var(--ink)}

/* hero */
.hero{padding:64px 0 72px}
.hero h1{font-size:clamp(44px,6.2vw,80px);line-height:1;letter-spacing:-0.025em;max-width:13ch}
.hero .lede{margin-top:24px;font-size:20px;color:var(--ink-soft);max-width:56ch}
.hero .who{display:flex;gap:14px;align-items:center;margin-top:28px}
.hero .who img{width:56px;height:56px;border-radius:50%;object-fit:cover;border:var(--border)}
.hero .who b{display:block;font-size:15px}
.hero .who span{font-size:14px;color:var(--ink-mute)}

/* the model: five lines */
.hero-grid{display:grid;grid-template-columns:1fr 1.05fr;gap:56px;align-items:center}
@media(max-width:980px){.hero-grid{grid-template-columns:1fr;gap:40px}}
.hero-cta{margin-top:30px}
.model{border:var(--border);background:var(--paper);box-shadow:var(--shadow)}
.model-row{display:grid;grid-template-columns:34px 1fr;gap:4px 14px;padding:16px 22px;border-top:1px solid var(--ink-10);align-items:baseline}
.model-row:first-child{border-top:0}
.model-row .n{font-family:var(--mono);font-size:12px;font-weight:700;color:var(--ink-mute);letter-spacing:.12em}
.model-row h3{font-size:20px;line-height:1.2}
.model-row p{grid-column:2;color:var(--ink-soft);font-size:15px}

/* three paths */
.paths{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
@media(max-width:900px){.paths{grid-template-columns:1fr}}
.path{display:flex;flex-direction:column;border:var(--border);background:var(--paper);padding:28px;box-shadow:var(--shadow);text-decoration:none;transition:transform .12s ease,box-shadow .12s ease}
a.path:hover{transform:translate(-2px,-2px);box-shadow:var(--shadow-hover)}
.path .tag{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--ink-mute)}
.path h3{font-size:30px;margin:10px 0 12px}
.path p{color:var(--ink-soft);flex:1}
.path .go{margin-top:22px;font-family:var(--mono);font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;border-top:1px solid var(--ink-10);padding-top:16px}
.path .go::after{content:" \2192"}
.path.lead{box-shadow:var(--shadow-accent)}

/* ideas */
.ideas-list{display:grid;grid-template-columns:repeat(2,1fr);gap:24px}
@media(max-width:820px){.ideas-list{grid-template-columns:1fr}}
.idea{border:var(--border);background:var(--paper);padding:26px 28px;display:flex;flex-direction:column;gap:10px}
.idea h3{font-size:24px;line-height:1.18}
.idea p{color:var(--ink-soft);flex:1}
.idea .meta{font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-mute)}
.idea.soon{background:transparent;border-style:dashed}

/* real output excerpt (shared) */
.out{border:var(--border);background:var(--paper);box-shadow:var(--shadow)}
.out-bar{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;padding:10px 16px;border-bottom:1.5px solid var(--ink);background:var(--surface-container);font-family:var(--mono);font-size:11px;font-weight:600;letter-spacing:.12em;text-transform:uppercase}
.out-bar .file{color:var(--ink-mute);text-transform:none;letter-spacing:.02em}
.out-body{padding:22px 24px}
.out-body h4{font-family:var(--mono);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent-text);margin:22px 0 8px}
.out-body h4:first-child{margin-top:0}
.out-body h5{font-family:var(--serif);font-size:18px;font-weight:700;margin:22px 0 6px}
.out-body pre{font-family:var(--mono);font-size:12.5px;white-space:pre-wrap;background:var(--surface-low);padding:12px}
.out-body p+p{margin-top:10px}
.out-body ul,.out-body ol{margin:8px 0 0;padding-left:20px}
.out-body li{margin:6px 0}
.out-body blockquote{margin:10px 0;padding:10px 14px;border-left:4px solid var(--orange);background:var(--surface-low);font-family:var(--serif);font-size:17px;line-height:1.45}
.out-body table{width:100%;border-collapse:collapse;font-size:14.5px;margin-top:8px}
.out-body th,.out-body td{text-align:left;vertical-align:top;padding:8px 10px;border-top:1px solid var(--ink-10)}
.out-body th{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-mute);border-top:0}
.out-body .note{font-size:13.5px;color:var(--ink-mute);margin-top:14px}
.out-body .big{font-family:var(--serif);font-size:21px;line-height:1.35}
.x{background:var(--ink);color:var(--ink);padding:0 .2em;user-select:none}
.inf{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-mute);border:1px solid var(--ink-20);padding:1px 5px;margin-right:4px}

/* stage nav + stages (system page) */
.stagenav{position:sticky;top:70px;z-index:20;background:var(--surface);border-bottom:1.5px solid var(--ink)}
.stagenav ol{list-style:none;margin:0 auto;padding:0 32px;max-width:var(--max);display:flex;gap:0;overflow-x:auto}
.stagenav a{display:block;white-space:nowrap;padding:14px 11px;font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;text-decoration:none;border-bottom:3px solid transparent}
.stagenav a:hover,.stagenav a.on{border-bottom-color:var(--orange)}
.stagenav b{color:var(--ink-mute);font-weight:600;margin-right:5px}
.stagenav li:first-child a{padding-left:0}
.stage{border-top:1.5px solid var(--ink);scroll-margin-top:120px}
.stage-top{display:grid;grid-template-columns:1fr 1fr;gap:48px;margin-bottom:40px}
@media(max-width:900px){.stage-top{grid-template-columns:1fr;gap:24px}}
.stage h2{font-size:clamp(32px,4vw,48px);line-height:1.05}
.stage .job{margin-top:14px;font-size:19px;color:var(--ink-soft)}
.kits{list-style:none;margin:0;padding:0;border:var(--border);background:var(--paper)}
.kits li{display:grid;grid-template-columns:178px 1fr;gap:14px;padding:12px 16px;border-top:1px solid var(--ink-10);font-size:15px}
.kits li:first-child{border-top:0}
.kits code{font-family:var(--mono);font-size:13px;font-weight:700}
.kits .new{font-family:var(--mono);font-size:9.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;background:var(--ink);color:var(--ink-inverse);padding:2px 5px;margin-left:6px;vertical-align:2px}
.kits .ran{font-family:var(--mono);font-size:9.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;border:1px solid var(--orange);color:var(--accent-text);padding:1px 5px;margin-left:6px;vertical-align:2px}
@media(max-width:560px){.kits li{grid-template-columns:1fr;gap:2px}}
.io{display:grid;grid-template-columns:.8fr 1.5fr;gap:28px;align-items:start}
@media(max-width:900px){.io{grid-template-columns:1fr}}
.in{border:1.5px dashed var(--ink);padding:20px 22px;background:var(--surface-low)}
.in .lab{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--ink-mute);display:block;margin-bottom:10px}
.in ul{margin:0;padding-left:18px}
.in li{margin:6px 0;font-size:15px}
.in code{font-family:var(--mono);font-size:13px;font-weight:700}
.io-arrow{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--ink-mute);margin:18px 0 0}
.more{margin-top:20px;display:flex;gap:22px;flex-wrap:wrap}
details.full{margin-top:18px;border:var(--border);background:var(--paper)}
details.full summary{cursor:pointer;padding:14px 18px;font-family:var(--mono);font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
details.full .out-body{border-top:1px solid var(--ink-10)}

/* dark band */
.dark{background:var(--char);color:var(--ink-inverse)}
.dark .head p,.dark p{color:var(--ink-inverse-soft)}
.dark .out{background:var(--char-2);border-color:var(--ink-inverse);box-shadow:4px 4px 0 var(--orange)}

/* workshop */
.dates{display:grid;grid-template-columns:1fr 1fr;gap:28px}
@media(max-width:820px){.dates{grid-template-columns:1fr}}
.date{border:var(--border);background:var(--paper);box-shadow:var(--shadow);padding:28px;display:flex;flex-direction:column;gap:12px}
.date .flag{align-self:flex-start;font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;background:var(--ink);color:var(--ink-inverse);padding:5px 9px}
.date h3{font-size:30px}
.date .when{color:var(--ink-soft)}
.date .amt{font-family:var(--serif);font-size:46px;font-weight:700;line-height:1}
.date .amt small{font-family:var(--mono);font-size:13px;letter-spacing:.12em;color:var(--ink-mute)}
.date .amt-note{font-size:14.5px;color:var(--ink-mute)}
.date .seats{font-family:var(--mono);font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;border-top:1px solid var(--ink-10);padding-top:12px}
.agenda{border:var(--border);background:var(--paper)}
.ag{display:grid;grid-template-columns:70px 1fr 200px;gap:24px;padding:22px 26px;border-top:1px solid var(--ink-10);align-items:start}
.ag:first-child{border-top:0}
.ag .t{font-family:var(--serif);font-size:30px;font-weight:700;line-height:1;color:var(--ink-mute)}
.ag h3{font-size:22px;margin-bottom:6px}
.ag p{color:var(--ink-soft)}
.ag .out-lab{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;border:1.5px solid var(--ink);padding:7px 9px;align-self:start;background:var(--surface-low)}
@media(max-width:820px){.ag{grid-template-columns:44px 1fr}.ag .out-lab{grid-column:2;justify-self:start}}
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px}
@media(max-width:820px){.two{grid-template-columns:1fr}}
.box{border:var(--border);background:var(--paper);padding:26px 28px}
.box h3{font-size:24px;margin-bottom:14px}
.box ol,.box ul{margin:0;padding-left:20px}
.box li{margin:8px 0;color:var(--ink-soft)}
.box li b{color:var(--ink)}
.quotes{display:grid;grid-template-columns:1fr 1fr;gap:28px}
@media(max-width:820px){.quotes{grid-template-columns:1fr}}
.quote{border-left:4px solid var(--orange);padding:4px 0 4px 20px}
.quote blockquote{margin:0;font-family:var(--serif);font-size:19px;line-height:1.45}
.quote cite{display:block;margin-top:12px;font-style:normal;font-size:14px;color:var(--ink-mute)}
.quote cite b{color:var(--ink)}
.faq details{border-top:1px solid var(--ink-10);padding:18px 0}
.faq details:last-child{border-bottom:1px solid var(--ink-10)}
.faq summary{cursor:pointer;font-family:var(--serif);font-size:20px;font-weight:600;list-style:none}
.faq summary::after{content:"+";float:right;font-family:var(--mono)}
.faq details[open] summary::after{content:"\2212"}
.faq .ans{margin-top:10px;color:var(--ink-soft);max-width:var(--max-read)}
.fit{border:var(--border);background:var(--orange-soft);padding:32px;display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;box-shadow:var(--shadow)}
.fit h3{font-size:28px}
.fit p{color:var(--ink-soft);margin-top:6px}

/* about */
.about{display:grid;grid-template-columns:280px 1fr;gap:48px;align-items:start}
@media(max-width:820px){.about{grid-template-columns:1fr}}
.about img{border:var(--border);box-shadow:var(--shadow);aspect-ratio:4/5;object-fit:cover;width:100%}
.about h2{font-size:clamp(28px,3.2vw,38px);margin-bottom:18px}
.about p{color:var(--ink-soft);max-width:var(--max-read)}
.about p+p{margin-top:14px}

footer{border-top:1.5px solid var(--ink);padding:36px 0 48px;font-size:14px;color:var(--ink-mute)}
.foot-row{display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap}
footer a{color:var(--ink)}


.io>*,.two>*,.stage-top>*,.hero-grid>*,.paths>*,.dates>*{min-width:0}
.out-body table{display:block;overflow-x:auto;max-width:100%}
.out-body code,.out-body a{overflow-wrap:anywhere}
.top .btn{white-space:nowrap}
@media(max-width:480px){.brand span:last-child{display:none}.out-body{padding:18px 16px}.model-row{padding:14px 16px}}

/* journey strip */
.journey{padding-bottom:72px}
.jtrack{display:flex;overflow-x:auto;padding:6px 32px 18px max(32px, calc((100vw - var(--max))/2 + 32px));scroll-padding-left:max(32px, calc((100vw - var(--max))/2 + 32px));scroll-snap-type:x mandatory}
.jtrack::after{content:'';flex:0 0 1px}
.jstep{flex:0 0 250px;scroll-snap-align:start;display:flex;flex-direction:column;gap:10px;border:var(--border);background:var(--paper);padding:18px 18px 20px;text-decoration:none;position:relative;margin-right:34px;box-shadow:var(--shadow);transition:transform .12s ease,box-shadow .12s ease}
.jstep:hover{transform:translate(-2px,-2px);box-shadow:var(--shadow-hover)}
.jstep:not(:last-child)::after{content:"\2192";position:absolute;right:-27px;top:50%;transform:translateY(-50%);font-family:var(--sans);font-size:18px;color:var(--ink-mute)}
.dark .jstep{color:var(--ink);border-color:var(--ink-inverse);box-shadow:4px 4px 0 var(--orange)}
.dark .jstep:not(:last-child)::after{color:var(--ink-inverse-mute)}
.jstep .jn{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.14em;color:var(--ink-mute)}
.jstep code{font-family:var(--mono);font-size:15px;font-weight:700}
.jstep .jq{font-family:var(--serif);font-size:16px;line-height:1.4}
/* the box */
.bxgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
@media(max-width:980px){.bxgrid{grid-template-columns:1fr 1fr}}
@media(max-width:620px){.bxgrid{grid-template-columns:1fr}}
.bx{border:var(--border);background:var(--paper)}
.bx h3{font-family:var(--mono);font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;padding:12px 16px;border-bottom:1.5px solid var(--ink);background:var(--surface-container)}
.bx ul{list-style:none;margin:0;padding:0}
.bx li{padding:10px 16px;border-top:1px solid var(--ink-10);font-size:14.5px;display:grid;grid-template-columns:1fr auto;gap:2px 10px}
.bx li:first-child{border-top:0}
.bx li code{font-family:var(--mono);font-size:13px;font-weight:700;grid-column:1}
.bx li span{grid-column:1;color:var(--ink-soft)}
.bx .tg{grid-column:2;grid-row:1;font-style:normal;font-family:var(--mono);font-size:9.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;padding:2px 5px;align-self:start}
.bx .tg.new{background:var(--ink);color:var(--ink-inverse)}
.bx .tg.help{border:1px solid var(--ink-20);color:var(--ink-mute)}
/* won't do */
.wgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:24px}
@media(max-width:980px){.wgrid{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.wgrid{grid-template-columns:1fr}}
.wn{border-top:3px solid var(--orange);padding-top:14px}
.wn h3{font-size:21px;color:var(--ink-inverse);margin-bottom:8px}
/* stills of real rendered output */
.shot{margin:0;border:var(--border);background:var(--paper);box-shadow:var(--shadow)}
.shot img{width:100%;height:auto;border-bottom:1.5px solid var(--ink)}
.shot figcaption{padding:10px 14px;font-size:13.5px;color:var(--ink-mute)}
.shots{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:28px}
@media(max-width:820px){.shots{grid-template-columns:1fr}}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.three>*{min-width:0}
@media(max-width:980px){.three{grid-template-columns:1fr}}
.stage.loop{background:var(--surface-container)}
.shots.car{grid-template-columns:repeat(6,1fr);gap:14px}
.shots.car .shot{box-shadow:3px 3px 0 var(--ink)}
.shots.car figcaption{padding:6px 10px;font-size:12px}
@media(max-width:980px){.shots.car{grid-template-columns:repeat(3,1fr)}}
@media(max-width:560px){.shots.car{grid-template-columns:repeat(2,1fr)}}
.sys-hero .hero-cta{display:flex;gap:24px;align-items:center;flex-wrap:wrap}

@media (prefers-reduced-motion: reduce){
  html{scroll-behavior:auto}
  .btn,.path,.jstep{transition:none}
  .btn:hover,.btn:active,a.path:hover,.jstep:hover{transform:none}
}
"""

def page(path_out, *, title, desc, canonical, current, body, depth):
    up = "../" * depth
    nav = [("/build/", "Home", "home", up or "./"),
           ("/build/#seats", "The Workshop", "workshop", (up or "./") + "#seats"),
           ("/build/system/", "The System", "system", up + "system/"),
           ("substack", "Free Ideas", "ideas", "https://loopsandletters.substack.com/")]
    cur = ' aria-current="page"'
    links = "".join(
        f'<a href="{href}"{cur if key == current else ""}>{label}</a>'
        for _, label, key, href in nav if key != "home")
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(title)}</title>
<meta name="description" content="{H.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{H.escape(title)}">
<meta property="og:description" content="{H.escape(desc)}">
<meta property="og:site_name" content="Build with Jose">
<meta property="og:image" content="https://joseplatero.com/build/og-build.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="{FAVICON}">
{FONTS}
<style>
{TOKENS}
{CSS}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap top-row">
    <a class="brand" href="{up or './'}" aria-label="Build with Jose home"><span class="brand-mark">{MARK}</span><span>Build with Jose</span></a>
    <nav class="primary" aria-label="Primary">{links}</nav>
    <a class="btn" href="{up or './'}#seats">Get A Seat</a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer>
  <div class="wrap foot-row">
    <span>Build with Jose · Toronto · <a href="{SUBSCRIBE}">Loops &amp; Letters on Substack</a> · <a href="{LINKEDIN}">LinkedIn</a></span>
    <span>No interview or offer is promised. The system is yours to run.</span>
  </div>
</footer>
</body>
</html>
"""
    # Sample names: no stock AI names (Jose's rule). The run files keep the
    # original; the pages use the name live since Dec 19 (Priya -> Rosalind).
    doc = doc.replace("Priya", "Rosalind").replace("priya", "rosalind")
    # Every link out opens in a new tab (Jose's rule). Same-site links stay put.
    import re as _re
    def _blank(m):
        tag = m.group(0)
        if "target=" in tag: return tag
        tag = tag.replace(' rel="noopener"', "")
        return tag[:-1] + ' target="_blank" rel="noopener">'
    doc = _re.sub(r'<a\b[^>]*\bhref="https?://[^"]*"[^>]*>', _blank, doc)
    out = HERE / path_out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    return out

# ------------------------------------------------------------------ front door
def front_journey():
    import _stages_new, _mdlite
    cards = "".join(
        f'<a class="jstep" href="system/#{sid}"><span class="jn">{i:02d}</span><code>{cmd}</code><span class="jq">{_mdlite.quote(line)}</span></a>'
        for i, (cmd, sid, line) in enumerate(_stages_new.JOURNEY, 1))
    return f'<div class="jtrack" role="list">{cards}</div>'

MODEL = [
    ("You are the product.", "What you have already solved is what you sell. Your title is only the shelf it sits on."),
    ("The hiring team is the user.", "Write for them, not about you. They read you on a phone, between two meetings."),
    ("A job post is the team telling you what they are losing.", "Read it for the loss first. Then the requirements make sense."),
    ("Each interviewer is a different user.", "One true story. A different weight in each room."),
    ("A few people you keep up with, not a blast.", "Know them properly. Bring them something before you ever ask."),
]

def front():
    rows = "".join(
        f'<div class="model-row"><span class="n">0{i}</span><h3>{h}</h3><p>{p}</p></div>'
        for i, (h, p) in enumerate(MODEL, 1))
    body = f"""
<section class="hero">
  <div class="wrap">
    <div class="hero-grid">
    <div>
    <span class="eyebrow">From The Hiring Side</span>
    <h1>Run your job search like a product.</h1>
    <p class="lede">I hire product, design and marketing people. Most of what I get sent is written for the wrong reader. This is the frame I would use if I were looking today.</p>
    <div class="who"><img src="jose.jpg" alt="" width="56" height="56"><div><b>Jose Platero</b><span>Director of Product, Design &amp; MarTech. I read applications every week.</span></div></div>
    <p class="hero-cta"><a class="btn" href="#paths">Pick a way in</a></p>
    </div>
    <div class="model" aria-label="The frame, in five lines">{rows}</div>
    </div>
  </div>
</section>

<section class="rule" id="paths">
  <div class="wrap">
    <div class="head">
      <span class="eyebrow">Three Ways In</span>
      <h2>Read it, run it, or build it with me.</h2>
      <p>Start where you are. The ideas are free. The system is the same thinking, turned into kits you run on your own laptop. The workshop is one morning where we set it up on your real search.</p>
    </div>
    <div class="paths">
      <a class="path" href="#ideas">
        <span class="tag">Free · Substack</span>
        <h3>The Ideas</h3>
        <p>How the other side reads you. Short posts, written from my seat. Read them first. If they land, the rest will make sense.</p>
        <span class="go">Read the ideas</span>
      </a>
      <a class="path lead" href="system/">
        <span class="tag">Job OS · 25 kits</span>
        <h3>The System</h3>
        <p>Eight stages and a daily loop, from picking targets to the offer call. See every kit at work on one real job post and a made-up candidate.</p>
        <span class="go">See it work</span>
      </a>
      <a class="path" href="workshop/">
        <span class="tag">Jan 16 · Jan 17</span>
        <h3>The Workshop</h3>
        <p>One morning, five people, your own search. Toronto in person on Saturday, or online on Sunday. You leave with the system running.</p>
        <span class="go">See the dates</span>
      </a>
    </div>
  </div>
</section>

<section class="rule" id="ideas">
  <div class="wrap">
    <div class="head">
      <span class="eyebrow">The Ideas · Free</span>
      <h2>Start with how the other side reads you.</h2>
      <p>Each post takes one line from the frame above and works it through. No signup wall.</p>
    </div>
    <div class="ideas-list">
      <article class="idea">
        <span class="meta">Lines 01 to 04 · Dec 18, 2026</span>
        <h3>You are the product. The interviewer is your user.</h3>
        <p>How to read a job post as a loss report, and prep each interview round like user research.</p>
        <a class="arrow" href="{POST_PRODUCT}" rel="noopener">Read it free ↗</a>
      </article>
      <article class="idea">
        <span class="meta">The reader · Aug 10, 2026</span>
        <h3>I'm the person who never wrote back.</h3>
        <p>Why strong people hear nothing back, from the person who reads the pile.</p>
        <a class="arrow" href="{POST_NEVER}" rel="noopener">Read it free ↗</a>
      </article>
      <article class="idea soon">
        <span class="meta">Line 05 · Coming soon</span>
        <h3>Networking is a warm circle, not a blast.</h3>
        <p>Go deep with a few people you already know, and bring them something before you ask.</p>
      </article>
      <article class="idea soon">
        <span class="meta">Line 02 · Coming soon</span>
        <h3>Write for someone reading on a phone.</h3>
        <p>If answering you takes them twenty minutes of work, it waits. Then it sinks.</p>
      </article>
    </div>
    <p style="margin-top:28px"><a class="arrow" href="{SUBSCRIBE}" rel="noopener">Get new posts by email ↗</a></p>
  </div>
</section>

<section class="dark journey" id="peek">
  <div class="wrap">
    <div class="head">
      <span class="eyebrow">Real Output · Not A Mock-Up</span>
      <h2>One real job post, through the whole system.</h2>
      <p>A real public post and a made-up candidate. Each step is one line, copied from what the kit wrote. The company name is blacked out.</p>
    </div>
  </div>
  {front_journey()}
  <div class="wrap"><p style="margin-top:22px"><a class="btn" href="system/">See every stage</a></p></div>
</section>

<script>
/* Old /build anchors moved to their own pages. Send old links there. */
(() => {{
  const moved = {{"#price": "workshop/#dates", "#agenda": "workshop/#agenda", "#faq": "workshop/#faq",
    "#room": "workshop/", "#outcomes": "workshop/", "#cta": "workshop/#dates", "#interviews": "system/#interviews",
    "#kits": "system/#box", "#machine": "system/#answered", "#founder": "#about"}};
  const to = moved[location.hash];
  if (to) location.replace(to);
}})();
</script>
<section class="rule" id="about">
  <div class="wrap about">
    <img src="jose.jpg" alt="Jose Platero" width="798" height="1200">
    <div>
      <span class="eyebrow">Who Is Writing This</span>
      <h2>Hi, I'm Jose. I sit on the hiring side.</h2>
      <p>I lead product and design teams, and I read applications every week. Most strong people I pass on are not weak. They are written for the wrong reader.</p>
      <p>My family came to Canada from El Salvador when I was three. I watched my parents start from zero, so I know what it costs to be good at something in a place that cannot see it yet.</p>
      <p>This is for anyone job hunting: switching careers, coming back after a break, a first job, or trained somewhere else. The frame is the same. What changes is your proof.</p>
    </div>
  </div>
</section>
"""
    return page("index.html", title="Build with Jose: run your job search like a product",
                desc="Run your job search like a product. Free ideas, the Job OS kits at work on a real job post, and a small January workshop with Jose.",
                canonical="https://joseplatero.com/build/", current="home", body=body, depth=0)

# ------------------------------------------------------------------ workshop
AGENDA = [
    ("Aim: pick your targets", "Your expertise, your interests and the market, mapped together. You leave this step with a short list of companies worth your time, each with a written reason.", "Target list"),
    ("Get Answered: your resume", "Your resume, read the way a hiring manager reads it. The rewrite starts from your own answers, not a template. You also read a job post for what the team is losing, and match your proof to it.", "Resume rewrite"),
    ("Connect: three people", "You pick three people you already know, learn what they care about, and draft a first note to each that is about them, not your ask.", "Three first notes"),
    ("Interviews: read the room", "Every interviewer is a different person with a different worry. You build a prep sheet for one real role, and practise the salary answer out loud.", "Prep sheet"),
    ("Launch: run it live", "One command puts everything on one page: your targets, your resume, your people, and the one company you go after first. Your first week is planned on real dates.", "System running"),
]

def workshop():
    ag = "".join(
        f'<div class="ag"><span class="t">0{i}</span><div><h3>{h}</h3><p>{p}</p></div><span class="out-lab">You build · {o}</span></div>'
        for i, (h, p, o) in enumerate(AGENDA, 1))
    body = f"""
<section class="hero">
  <div class="wrap">
    <span class="eyebrow">The Workshop · January</span>
    <h1>One morning on your own search.</h1>
    <p class="lede">Five people a day, so everyone gets their own work read, not just the slides. We set up the system on your laptop, on your real targets, and I read each piece from my side as you build it.</p>
  </div>
</section>

<section class="rule" id="dates">
  <div class="wrap">
    <div class="head">
      <span class="eyebrow">Two Mornings · Five Seats Each</span>
      <h2>Same morning, two ways in.</h2>
      <p>10am to 2pm both days. The first two seats in each are early bird. Sales close Jan 14.</p>
    </div>
    <div class="dates">
      <article class="date">
        <span class="flag">In person</span>
        <h3>Sat Jan 16 · Toronto</h3>
        <p class="when">10am to 2pm · Downtown Toronto · I walk the room all morning.</p>
        <div class="amt">$299 <small>CAD</small></div>
        <p class="amt-note">Early bird, first 2 seats · then $349</p>
        <p class="seats">5 seats</p>
        <a class="btn block" href="{LUMA_SAT}" rel="noopener">Save Your Seat · Jan 16</a>
      </article>
      <article class="date">
        <span class="flag">Online</span>
        <h3>Sun Jan 17 · Online</h3>
        <p class="when">10am to 2pm ET · Live on video · Same kits, same steps.</p>
        <div class="amt">$199 <small>CAD</small></div>
        <p class="amt-note">Early bird, first 2 seats · then $249</p>
        <p class="seats">5 seats</p>
        <a class="btn block" href="{LUMA_SUN}" rel="noopener">Save Your Seat · Jan 17</a>
      </article>
    </div>
  </div>
</section>

<section class="rule" id="agenda">
  <div class="wrap">
    <div class="head">
      <span class="eyebrow">The Morning · 10am To 2pm</span>
      <h2>Five steps, each one built on your own work.</h2>
      <p>Hands on, on your own laptop. Every step starts from a kit, so your time goes into making it yours. You can see each kit's real output on <a href="../system/">the System page</a>.</p>
    </div>
    <div class="agenda">{ag}</div>
  </div>
</section>

<section class="rule">
  <div class="wrap two">
    <div class="box">
      <h3>You bring</h3>
      <ol>
        <li><b>A real job post</b>, one you actually want.</li>
        <li><b>Your resume</b>, the one you are sending now.</li>
        <li><b>Your messages</b>, what you have been sending people.</li>
        <li><b>A laptop</b> and a paid Claude plan, about $20 USD a month. I send a setup guide when you register.</li>
      </ol>
    </div>
    <div class="box">
      <h3>You leave with</h3>
      <ul>
        <li>A short list of companies, each with the problem you would help them fix.</li>
        <li>Your resume read the way a hiring manager reads it, with the rewrite started.</li>
        <li>Three people you already know, and a first note to each that is about them.</li>
        <li>A prep sheet for your next interview, round by round.</li>
        <li>The Job OS download, yours to keep, with updates.</li>
      </ul>
    </div>
  </div>
</section>

<section class="rule">
  <div class="wrap">
    <div class="head">
      <span class="eyebrow">From People I Mentored</span>
      <h2>What they took from it.</h2>
    </div>
    <div class="quotes">
      <div class="quote"><blockquote>Networking is about relationships, not transactions: the ROI shows up later, not immediately. Treat interviews as practice, not pass/fail: every round teaches you something.</blockquote><cite><b>Leah</b> · Product Designer</cite></div>
      <div class="quote"><blockquote>He not only helped me with Product management preparation, but also constantly motivated me throughout the process.</blockquote><cite><b>Hasikaa</b> · Product Operations Manager</cite></div>
    </div>
  </div>
</section>

<section class="rule faq" id="faq">
  <div class="wrap">
    <div class="head"><span class="eyebrow">Questions</span><h2>Before you book.</h2></div>
    <details open><summary>Who is this for?</summary><div class="ans">Anyone job hunting. Product, design, engineering, data, marketing and operations people. Career switchers, new grads, people coming back after a break, people trained outside North America. If you have been sending applications and hearing nothing back, start here.</div></details>
    <details><summary>Do I need to code?</summary><div class="ans">No. If you can write an email, you can run the kits. You need a laptop and a paid Claude plan, about $20 USD a month. I send a setup guide when you register, so it is ready before the morning starts.</div></details>
    <details><summary>Will one morning get me a job?</summary><div class="ans">No. One morning gets your system built and pointed at real targets. The job comes from running it in the weeks after. I will not promise you interviews or offers. Anyone who does is guessing.</div></details>
    <details><summary>Which morning should I pick?</summary><div class="ans">They are the same workshop. Pick Saturday if you want me in the room in Toronto. Pick Sunday if you are elsewhere or would rather work from home.</div></details>
    <details><summary>Is this immigration or visa advice?</summary><div class="ans">No. I teach how hiring reads you: targeting, positioning, people and interviews. For immigration questions, talk to a licensed professional.</div></details>
    <details><summary>Who is this not for?</summary><div class="ans">It is not a job board and not a resume service. Nobody hands you openings. It is for people who will run the system themselves in the weeks after.</div></details>
  </div>
</section>

<section class="rule">
  <div class="wrap">
    <div class="fit">
      <div><h3>Not sure it fits?</h3><p>Message me and we'll do 15 minutes first.</p></div>
      <a class="btn ghost" href="{LINKEDIN}" rel="noopener">Message Me</a>
    </div>
  </div>
</section>
"""
    return page("workshop/index.html", title="Job OS workshop: Jan 16 Toronto, Jan 17 online",
                desc="One morning on your own job search with Jose. Sat Jan 16 in Toronto or Sun Jan 17 online, 10am to 2pm, five seats each.",
                canonical="https://joseplatero.com/build/workshop/", current="workshop", body=body, depth=1)

def workshop_redirect():
    """The workshop is the front door now. Keep the old URL working."""
    out = HERE / "workshop" / "index.html"
    out.write_text('''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Job OS workshop</title>
<meta name="robots" content="noindex"><link rel="canonical" href="https://joseplatero.com/build/">
<meta http-equiv="refresh" content="0; url=../#seats">
<script>location.replace('../' + ({'#agenda':'#morning','#faq':'#faq'}[location.hash] || '#seats'));</script>
</head><body><p><a href="../#seats">The workshop dates are on the Build page.</a></p></body></html>
''')
    return out

if __name__ == "__main__":
    import importlib.util, sys
    import _front, _sales
    CSS += _front.CSS + _sales.CSS
    for f in (_sales.front(page), workshop_redirect()):
        print("wrote", f.relative_to(ROOT))
    sp = HERE / "_system.py"
    if sp.exists():
        spec = importlib.util.spec_from_file_location("_system", sp)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        print("wrote", mod.build(page).relative_to(ROOT))
