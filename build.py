NAME="Rahul Vishwakarma"
EMAIL="rahulvishwakarma210806@gmail.com"
GH="https://github.com/rahul-vishwakarma210806"
LC="https://leetcode.com/u/rahul_vishwakarma_/"
LI="https://www.linkedin.com/in/rahul-vishwakarma-639b88382/"
NAV=[("Overview","index.html"),("Project","projects.html"),("Skills","skills.html"),("Profiles","profiles.html"),("About","about.html"),("Terminal","terminal.html"),("Contact","contact.html")]
FAV="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230a1226'/%3E%3Cpath d='M18 46V18h16a9 9 0 0 1 2 17.8L46 46' fill='none' stroke='%2322d3ee' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E"
def ext(u,t,cls=""):
    return f'<a class="{cls}" href="{u}" target="_blank" rel="noopener noreferrer">{t}</a>'
def page(fn,title,desc,body,active,script=""):
    nav="".join(f'<a href="{h}"{" class=\"on\" aria-current=\"page\"" if n==active else ""}>{n}</a>' for n,h in NAV)
    open(fn,"w").write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#05070d">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="icon" href="{FAV}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
<a class="logo" href="index.html" aria-label="{NAME} home"><span class="mark">RV</span><span class="lt"><b>{NAME}</b><small>CS &amp; AI · B.Tech</small></span></a>
<button id="menu" class="menu" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span></span><span></span><span></span></button>
<nav id="nav">{nav}</nav>
</div></header>
<main id="main" class="wrap">{body}</main>
<footer class="wrap foot"><span><i class="dot"></i> {NAME} · Greater Noida, India</span>
<span class="links">{ext(GH,"GitHub")}{ext(LC,"LeetCode")}{ext(LI,"LinkedIn")}<a href="mailto:{EMAIL}">Email</a></span></footer>
<script src="app.js"></script>{script}</body></html>''')

FEATS=[
("Volume &amp; structure",["Multiple Point of Control (POC) levels","Anchored VWAP analysis","Daily, weekly, monthly and yearly reference levels","Buyer, battle and seller zones","High-volume candle detection","Swing high and swing low identification","Liquidity sweep detection"]),
("Trend &amp; momentum",["EMA 9, EMA 21, EMA 50 and EMA 200","RSI and ATR indicators","Fibonacci levels","Bullish and bearish flag pattern approximations"]),
("Signals &amp; tracking",["Blue Whale volume/POC cluster signal","BUY and SELL signals","Entry, stop-loss and take-profit tracking","Dashboard displaying relevant market information"]),
]
def feats():
    n=0;o=""
    for g,items in FEATS:
        li=""
        for it in items:
            n+=1;li+=f'<li><span class="n">{n:02d}</span>{it}</li>'
        o+=f'<div class="panel"><h3>{g}</h3><ul class="flist">{li}</ul></div>'
    return o

chart='''<div class="panel chartp" id="lab">
<div class="phead"><span class="ptitle"><i class="dot"></i> Indicator layers</span><span class="muted mono">concept diagram</span></div>
<svg id="chart" viewBox="0 0 640 300" role="img" aria-label="Illustrative candlestick chart showing the indicator layers the project uses"></svg>
<div class="chips" id="layers" role="group" aria-label="Toggle chart layers">
<button class="chip on" data-l="ema" aria-pressed="true">EMAs</button>
<button class="chip on" data-l="poc" aria-pressed="true">POC</button>
<button class="chip on" data-l="vwap" aria-pressed="true">Anchored VWAP</button>
<button class="chip on" data-l="zones" aria-pressed="true">Zones</button>
<button class="chip on" data-l="sig" aria-pressed="true">BUY / SELL</button>
</div>
<p class="note">Illustrative diagram with generated candles, not real market data. It shows how the layers sit on a chart.</p>
</div>'''

home=f'''
<section class="hero">
<div class="hero-l">
<p class="status mono"><i class="dot pulse"></i> Open to learning and building</p>
<h1>{NAME}</h1>
<p class="sub">Aspiring Software Engineer <span class="sep">|</span> Computer Science &amp; AI Student</p>
<p class="lead">Third-year B.Tech student at Galgotias College of Engineering and Technology, Greater Noida. I like programming, problem-solving and building practical projects, including a Pine Script trading indicator for TradingView.</p>
<div class="cta"><a class="btn pri" href="projects.html">View project</a><a class="btn" href="contact.html">Get in touch</a></div>
<div class="plinks">{ext(GH,"GitHub","pl")}{ext(LC,"LeetCode","pl")}{ext(LI,"LinkedIn","pl")}</div>
</div>
<div class="hero-r panel sys">
<div class="phead"><span class="ptitle"><i class="dot pulse"></i> Profile status</span><span class="muted mono">online</span></div>
<dl class="kv">
<div><dt>Name</dt><dd>{NAME}</dd></div>
<div><dt>Degree</dt><dd>B.Tech, Computer Science and AI</dd></div>
<div><dt>Year</dt><dd>3rd year</dd></div>
<div><dt>College</dt><dd>Galgotias College of Engineering and Technology</dd></div>
<div><dt>Location</dt><dd>Greater Noida, India</dd></div>
<div><dt>Featured</dt><dd>LET'S TRADE BRO</dd></div>
</dl>
<div class="bars" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
</div>
</section>

<section>
<div class="head"><h2>Featured project</h2><a class="more" href="projects.html">Full breakdown</a></div>
<article class="panel feat glow">
<div class="feat-l">
<p class="mono muted">TradingView · Pine Script v6</p>
<h3 class="big">LET'S TRADE BRO</h3>
<p>An independent TradingView indicator that analyzes ETHUSDT market structure, volume behavior and price levels, and highlights potential trading opportunities on the 30-minute chart.</p>
<div class="tags"><span>Pine Script v6</span><span>TradingView</span><span>Technical analysis</span><span>Volume analysis</span><span>Market structure</span></div>
<div class="cta"><a class="btn pri" href="projects.html">Read the case study</a></div>
</div>
<dl class="kv feat-r">
<div><dt>Market</dt><dd>Binance ETHUSDT</dd></div>
<div><dt>Timeframe</dt><dd>30-minute chart</dd></div>
<div><dt>Language</dt><dd>Pine Script v6</dd></div>
<div><dt>Features</dt><dd>15 components</dd></div>
</dl>
</article>
</section>

<section>
<h2>Explore</h2>
<div class="grid3">
<a class="panel tile" href="skills.html"><h3>Skills</h3><p>The tools and concepts used in my work.</p></a>
<a class="panel tile" href="profiles.html"><h3>Coding profiles</h3><p>GitHub, LeetCode and LinkedIn.</p></a>
<a class="panel tile" href="terminal.html"><h3>Terminal</h3><p>Browse this portfolio with commands.</p></a>
</div></section>
'''
page("index.html",f"{NAME} — Aspiring Software Engineer","Portfolio of Rahul Vishwakarma, third-year B.Tech Computer Science and AI student at Galgotias College of Engineering and Technology.",home,"Overview")

proj=f'''
<section class="phero"><p class="mono muted">Featured project · Pine Script v6</p>
<h1 class="h1s">LET'S TRADE BRO</h1>
<p class="lead">An independent TradingView indicator for analyzing ETHUSDT market structure, volume behavior, price levels and potential trading opportunities.</p>
<dl class="kv inline"><div><dt>Market</dt><dd>Binance ETHUSDT</dd></div><div><dt>Timeframe</dt><dd>30 minutes</dd></div><div><dt>Platform</dt><dd>TradingView</dd></div><div><dt>Language</dt><dd>Pine Script v6</dd></div></dl>
</section>
<section class="two">
<div><h2>Overview</h2><p>LET'S TRADE BRO brings several kinds of market information onto a single TradingView chart: volume-based price levels, trend references, momentum readings, structure points and a signal dashboard. It is built for the Binance ETHUSDT market and tuned for the 30-minute chart.</p>
<h2>The problem it addresses</h2><p>Reading volume, structure and trend across many separate tools is slow and easy to get wrong. This indicator puts those references in one place so a chart can be read faster and more consistently.</p></div>
{chart}
</section>
<section><h2>Feature breakdown</h2><div class="grid3">{feats()}</div></section>
<section class="two">
<div class="panel"><h3>Technologies used</h3><div class="tags"><span>TradingView</span><span>Pine Script v6</span><span>Technical analysis</span><span>Volume analysis</span><span>Market structure analysis</span></div></div>
<div class="panel"><h3>Important notes</h3>
<p class="small">This is an independent approximation inspired by the general idea of whale and volume analysis tools. It does not replicate Whale Scanner Pro or any proprietary indicator.</p>
<p class="small">No backtest results, accuracy, win rate or returns are claimed. This is a learning project and not financial advice.</p></div>
</section>
<section class="two">
<div class="panel"><h3>What I learned</h3><ul class="plain">
<li>Working in Pine Script v6 and TradingView's execution model.</li>
<li>Combining volume profile ideas, VWAP and moving averages in one coherent tool.</li>
<li>Turning chart concepts such as swings, sweeps and flags into rules a program can check.</li>
<li>Tracking entry, stop-loss and take-profit levels in code, and presenting information clearly on a dashboard.</li></ul></div>
<div class="panel"><h3>Future improvements</h3><ul class="plain">
<li>Systematic backtesting to measure how the signals actually behave.</li>
<li>Alerts for BUY, SELL and Blue Whale signals.</li>
<li>Testing on more timeframes and markets.</li>
<li>Configurable inputs for each feature.</li></ul></div>
</section>
'''
page("projects.html",f"LET'S TRADE BRO — {NAME}","LET'S TRADE BRO: an independent Pine Script v6 TradingView indicator for Binance ETHUSDT market structure and volume analysis.",proj,"Project")

skills=[("Trading indicator development",["Pine Script v6","TradingView"]),("Market analysis concepts",["Technical analysis","Volume analysis","Market structure analysis"]),("Indicators used",["EMA","RSI","ATR","VWAP","Fibonacci"]),("Web development",["HTML","CSS","JavaScript","Vercel"])]
sk="".join(f'<div class="panel"><h3>{k}</h3><div class="tags">{"".join(f"<span>{x}</span>" for x in v)}</div></div>' for k,v in skills)
page("skills.html",f"Skills — {NAME}","Technical skills of Rahul Vishwakarma.",f'<section class="phero"><h1 class="h1s">Technical skills</h1><p class="lead">Tools and concepts I have used in my work. This list is limited to what my project and this portfolio actually use.</p></section><section><div class="grid2">{sk}</div></section>',"Skills")

def pc(name,url,handle,desc):
    return f'<a class="panel pcard glow" href="{url}" target="_blank" rel="noopener noreferrer"><h3>{name}</h3><p class="mono muted">{handle}</p><p>{desc}</p><span class="more">Open profile</span></a>'
profiles=pc("GitHub",GH,"rahul-vishwakarma210806","Source code and repositories.")+pc("LeetCode",LC,"rahul_vishwakarma_","Problem-solving practice.")+pc("LinkedIn",LI,"rahul-vishwakarma-639b88382","Education and professional profile.")
page("profiles.html",f"Coding profiles — {NAME}","GitHub, LeetCode and LinkedIn profiles of Rahul Vishwakarma.",f'<section class="phero"><h1 class="h1s">Coding profiles</h1><p class="lead">Find me on these platforms. Each card opens the live profile.</p></section><section><div class="grid3">{profiles}</div></section>',"Profiles")

about=f'''<section class="phero"><h1 class="h1s">About me</h1></section>
<section class="two"><div class="prose">
<p>I'm {NAME}, a third-year B.Tech student in Computer Science and Artificial Intelligence at Galgotias College of Engineering and Technology, Greater Noida.</p>
<p>I'm interested in software engineering, programming and problem-solving, and I learn best by building practical projects. My main project so far is LET'S TRADE BRO, a TradingView indicator written in Pine Script v6 for analyzing ETHUSDT market structure and volume.</p>
<p>I'm still early in my career and focused on strengthening my fundamentals, practicing problem-solving, and building things that work.</p>
<div class="cta"><a class="btn pri" href="projects.html">See my project</a><a class="btn" href="contact.html">Contact me</a></div></div>
<div class="panel"><h3>Education</h3><dl class="kv"><div><dt>Degree</dt><dd>B.Tech, Computer Science and Artificial Intelligence</dd></div><div><dt>College</dt><dd>Galgotias College of Engineering and Technology</dd></div><div><dt>City</dt><dd>Greater Noida, India</dd></div><div><dt>Current year</dt><dd>3rd year</dd></div></dl></div></section>'''
page("about.html",f"About — {NAME}","About Rahul Vishwakarma, a third-year B.Tech Computer Science and AI student.",about,"About")

contact=f'''<section class="phero"><h1 class="h1s">Contact</h1><p class="lead">The best way to reach me is by email. I'm also on LinkedIn and GitHub.</p></section>
<section class="grid2">
<div class="panel glow"><h3>Email</h3><p class="mono emailv" id="emailv">{EMAIL}</p>
<div class="cta"><a class="btn pri" href="mailto:{EMAIL}">Send an email</a><button class="btn" id="copy" type="button">Copy address</button></div><p class="note" id="copied" role="status" aria-live="polite"></p></div>
<div class="panel"><h3>Elsewhere</h3><div class="stack">{ext(LI,"LinkedIn","btn wide")}{ext(GH,"GitHub","btn wide")}{ext(LC,"LeetCode","btn wide")}</div></div>
</section>'''
page("contact.html",f"Contact — {NAME}","Contact Rahul Vishwakarma by email, LinkedIn or GitHub.",contact,"Contact")

term='''<section class="phero"><h1 class="h1s">Terminal</h1><p class="lead">Type a command and press Enter. Try <code>help</code>.</p></section>
<section><div class="term" id="term" role="application" aria-label="Interactive terminal">
<div class="tbar"><i></i><i></i><i></i><span class="mono">rahul@portfolio: ~</span></div>
<div class="tbody" id="tbody"><div id="tout" aria-live="polite"></div>
<label class="tline"><span class="tp">rahul@portfolio:~$</span><input id="tin" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Terminal command"></label></div></div>
<div class="chips" id="tchips"><button class="chip" data-c="help">help</button><button class="chip" data-c="about">about</button><button class="chip" data-c="projects">projects</button><button class="chip" data-c="skills">skills</button><button class="chip" data-c="github">github</button><button class="chip" data-c="leetcode">leetcode</button><button class="chip" data-c="linkedin">linkedin</button><button class="chip" data-c="contact">contact</button><button class="chip" data-c="clear">clear</button></div></section>'''
page("terminal.html",f"Terminal — {NAME}","Interactive terminal for exploring the portfolio of Rahul Vishwakarma.",term,"Terminal",'<script src="terminal.js"></script>')

open("vercel.json","w").write('''{
  "cleanUrls": true,
  "trailingSlash": false,
  "headers": [
    {"source": "/(.*)", "headers": [
      {"key": "X-Content-Type-Options", "value": "nosniff"},
      {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"}
    ]}
  ]
}
''')
open("README.md","w").write(f'''# {NAME} — Portfolio

A static HTML, CSS and JavaScript portfolio. There is no build step, no backend and no API keys.

## Files
- `index.html`, `projects.html`, `skills.html`, `profiles.html`, `about.html`, `terminal.html`, `contact.html`
- `style.css`, `app.js` (navigation, chart, copy button), `terminal.js` (terminal commands)
- `vercel.json` (clean URLs and basic headers)
- `build.py` regenerates the HTML pages. Optional: run `python3 build.py` after editing it.

## Run locally
```
python3 -m http.server 8000
```
Open http://localhost:8000

## Deploy to Vercel (dashboard)
1. Push this folder to a new GitHub repository (the files must be at the repository root).
2. Sign in at https://vercel.com with GitHub and click **Add New → Project**.
3. Import the repository.
4. Framework Preset: **Other**. Leave Build Command and Output Directory empty.
5. Click **Deploy**. Your site will be live at a `.vercel.app` address.

## Deploy with the CLI
```
npm i -g vercel
vercel --prod
```

## Updating content
Edit the text in `build.py` (or directly in the `.html` files), then redeploy.
''')
