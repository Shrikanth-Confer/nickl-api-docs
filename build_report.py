#!/usr/bin/env python3
"""Build ONE self-contained, interactive report.html from the per-repo audits.
Reads repos/<folder>/audits/audit.md (+ docs/api.md), renders markdown to HTML,
and inlines everything (CSS + minimal JS) so the single file renders offline.
Optional inputs at repo root: _review.md (Review & Score section)."""
import os, html, re, markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
MD_EXT = ['tables', 'fenced_code', 'sane_lists']

def md2html(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding='utf-8') as f:
        return markdown.markdown(f.read(), extensions=MD_EXT)

def esc(s):
    return html.escape(str(s))

# ---- repo metadata (from the landing index.html triage) -------------------
# group: api | consumer | none ; badge: high|medium|low|none|consumer|empty
REPOS = [
 ("pyromart","pyromart","high","PHP / CS-Cart Multi-Vendor","1.1 GB","119+ entities · 300+ endpoints","Core e-commerce platform. 4 API surfaces: Core REST (api.php), Smart App (sapi.php), Storefront REST, GraphQL.","api"),
 ("aeptfgv2","AEPTFGV2","medium","Express.js + Vite","2.1 MB","24 endpoints","Investor–founder matching platform with deck analysis and credits.","api"),
 ("aep-tfg","AEP-TFG","medium","Express.js + Prisma","2.2 MB","18 endpoints","Earlier investor–founder matching with progression tracking.","api"),
 ("nickl-iq","Nickl.IQ","medium","Express.js + Stripe","1.8 MB","8 endpoints","SKU analytics with Stripe subscription management.","api"),
 ("pyromart-products","Pyromart-Products","low","Django REST","636 KB","3 endpoints","Firework product management Django REST API.","api"),
 ("galaxy-dash","GalaxyDash","low","Express.js","1.1 MB","2 endpoints","Dashboard scaffold with boilerplate endpoints.","api"),
 ("builder-quantum-haven","builder-quantum-haven","low","Express.js","1.5 MB","2 endpoints","Dashboard scaffold with boilerplate endpoints.","api"),
 ("lzb-dashboard-web","LZB-Dashboard-Web","low","Next.js","20 MB","1 endpoint","La-Z-Boy sales dashboard with AWS Bedrock chat.","api"),
 ("mobile","mobile","consumer","React Native","5.4 MB","consumer","Consumes pyromart Smart API + Authorize.net.","consumer"),
 ("mobile-pos","mobile-POS","consumer","React Native RTK","12 MB","consumer","Consumes pyromart Smart API for POS.","consumer"),
 ("customer-app","CustomerApp","consumer","React Native","114 MB","consumer","Consumer mobile app, 28+ Smart API entities.","consumer"),
 ("vendor-app","VendorApp","consumer","React Native","94 MB","consumer","Vendor mobile app, 17+ Vn* API entities.","consumer"),
 ("web-pos","web-POS","consumer","React Native Expo","19 MB","consumer","Web POS app, consumes Smart API.","consumer"),
 ("tab-pos","tab-POS","consumer","React Native Expo","18 MB","consumer","Tablet POS app, consumes Smart API.","consumer"),
 ("dillpixel-pos","DillPixelPOS","consumer","React Native","73 MB","consumer","Paytrace POS app, consumes Paytrace API.","consumer"),
 ("builder-echo-hub","Builder-echo-hub","none","Vite frontend","2.2 MB","0 endpoints","Frontend-only Vite application.","none"),
 ("nicklpay-digital-assistant","nicklpay-digital-assistant","none","React (CRA)","1.5 MB","0 endpoints","AWS Bedrock client frontend.","none"),
 ("lzb-dashboard","LZB-Dashboard","none","Python Streamlit","148 MB","0 endpoints","Data visualization dashboard.","none"),
 ("devops","devops","none","Ansible","396 KB","0 endpoints","Deployment infrastructure configs.","none"),
 ("nicklpay-dash","NicklpayDash","empty","—","124 KB","0 endpoints","Empty repository.","none"),
]

GROUPS = [("api","API-Bearing"),("consumer","Consumer Apps (Smart-API clients)"),("none","No-API · Frontend · Empty")]

# ---- security findings (verified flag from the S7 source check) -------------
SECURITY = [
 ("critical", True,  "Admin backdoor in <b>pyromart</b>: <code>admin.php?let_me_2332jsd&amp;user_id=N</code> auto-logs in as any user.", "Confirmed present in <code>pyromart/admin.php</code> on the analysis host."),
 ("high",     True,  "Hardcoded Stripe test key in <b>Nickl.IQ</b> source (<code>sk_test_…</code>).", "Confirmed in 4 files (value not shown)."),
 ("high",     False, "Hardcoded API credentials in <b>VendorApp</b> and <b>CustomerApp</b>.", "From the audit; not independently re-verified in this pass."),
 ("high",     True,  "Zero authentication on the Express apps (<b>AEPTFGV2, AEP-TFG, Nickl.IQ</b>).", "CORS/open-route posture confirmed in AEP-TFG server."),
 ("medium",   False, "Raw SQL debug endpoints exposed in <b>AEP-TFG</b> (<code>/debug/*</code>).", "From the audit."),
 ("medium",   True,  "CORS set to <code>origin: \"*\"</code> on the Express apps.", "Confirmed in <code>AEP-TFG/server/app.ts</code>."),
]

STATS = [("20","Repositories"),("119+","API Entities"),("300+","Endpoint Variations"),("8","API-Bearing Repos")]

def render():
    repo_by_group = {g: [] for g,_ in GROUPS}
    for r in REPOS:
        repo_by_group[r[7]].append(r)

    # sidebar nav
    nav = ['<a class="nav-top" href="#overview">Overview</a>',
           '<a class="nav-top" href="#security">Security &amp; Verification</a>',
           '<a class="nav-top" href="#review">Review &amp; Score</a>']
    for gid, gtitle in GROUPS:
        nav.append(f'<div class="nav-group">{esc(gtitle)} <span class="cnt">{len(repo_by_group[gid])}</span></div>')
        for r in repo_by_group[gid]:
            folder,name,badge=r[0],r[1],r[2]
            nav.append(f'<a class="nav-repo" href="#repo-{folder}" data-name="{esc(name.lower())}" data-badge="{badge}">'
                       f'<span class="dot dot-{badge}"></span>{esc(name)}</a>')
    nav_html = "\n".join(nav)

    # repo sections
    sections = []
    BADGE_LABEL={"high":"HIGH","medium":"MEDIUM","low":"LOW","none":"NO API","consumer":"CONSUMER","empty":"EMPTY"}
    for gid, gtitle in GROUPS:
        sections.append(f'<h2 class="group-h" id="grp-{gid}">{esc(gtitle)}</h2>')
        for r in repo_by_group[gid]:
            folder,name,badge,stack,size,endpoints,desc,_=r
            audit = md2html(os.path.join(ROOT,"repos",folder,"audits","audit.md")) or "<p><em>No audit file.</em></p>"
            api   = md2html(os.path.join(ROOT,"repos",folder,"docs","api.md"))
            api_block = (f'<details class="sub"><summary>📘 Detailed API Docs (api.md)</summary>'
                         f'<div class="md">{api}</div></details>') if api else ""
            sections.append(f'''
<details class="repo" id="repo-{folder}" data-name="{esc(name.lower())}" data-badge="{badge}">
  <summary>
    <span class="chev">▸</span>
    <span class="repo-name">{esc(name)}</span>
    <span class="badge badge-{badge}">{BADGE_LABEL[badge]}</span>
    <span class="repo-meta">{esc(stack)} · {esc(size)} · {esc(endpoints)}</span>
  </summary>
  <div class="repo-body">
    <p class="desc">{esc(desc)}</p>
    {api_block}
    <div class="md">{audit}</div>
  </div>
</details>''')
    sections_html = "\n".join(sections)

    # security list
    sev_order={"critical":0,"high":1,"medium":2}
    sec_items=[]
    for sev,verified,text,note in sorted(SECURITY,key=lambda x:sev_order.get(x[0],9)):
        vb = '<span class="vtag vtag-yes">✔ VERIFIED</span>' if verified else '<span class="vtag vtag-no">audit-reported</span>'
        sec_items.append(f'<li class="sev-{sev}"><span class="sev-badge sev-{sev}">{sev.upper()}</span> {text} {vb}<div class="sec-note">{note}</div></li>')
    sec_html="\n".join(sec_items)

    review = md2html(os.path.join(ROOT,"_review.md")) or "<p><em>Review pending.</em></p>"
    stats_html="".join(f'<div class="stat"><div class="num">{esc(n)}</div><div class="lbl">{esc(l)}</div></div>' for n,l in STATS)

    return TEMPLATE.format(nav=nav_html, sections=sections_html, security=sec_html,
                           review=review, stats=stats_html)

TEMPLATE = r'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pyromartinc / Nickl — API Audit Report</title>
<style>
 :root{{--bg:#0d1117;--panel:#161b22;--panel2:#1c2230;--ink:#e6edf3;--muted:#8b949e;--line:#30363d;--blue:#58a6ff;--green:#3fb950;--yellow:#d29922;--red:#f85149;--code:#0b0f15;}}
 *{{box-sizing:border-box;margin:0;padding:0}}
 body{{background:var(--bg);color:var(--ink);font:15px/1.6 -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;display:flex}}
 a{{color:var(--blue);text-decoration:none}} a:hover{{text-decoration:underline}}
 code{{background:var(--code);border:1px solid var(--line);border-radius:5px;padding:.5px 5px;font-family:ui-monospace,'SF Mono',Consolas,monospace;font-size:.85em}}
 /* sidebar */
 .side{{width:280px;flex:0 0 280px;height:100vh;position:sticky;top:0;overflow-y:auto;background:var(--panel);border-right:1px solid var(--line);padding:16px 12px}}
 .side h1{{font-size:15px;color:var(--blue);margin-bottom:2px}} .side .sub{{font-size:11px;color:var(--muted);margin-bottom:12px}}
 #filter{{width:100%;padding:7px 10px;background:var(--code);border:1px solid var(--line);border-radius:7px;color:var(--ink);font-size:13px;margin-bottom:6px}}
 .fbtns{{display:flex;gap:6px;margin-bottom:10px}} .fbtns button{{flex:1;font-size:11px;padding:5px;background:var(--panel2);border:1px solid var(--line);border-radius:6px;color:var(--muted);cursor:pointer}} .fbtns button:hover{{color:var(--ink);border-color:var(--blue)}}
 .nav-top{{display:block;padding:6px 8px;border-radius:6px;font-size:13px;font-weight:600}} .nav-top:hover{{background:var(--panel2);text-decoration:none}}
 .nav-group{{font-size:10.5px;text-transform:uppercase;letter-spacing:.5px;color:var(--muted);margin:12px 0 4px;padding:0 8px}} .nav-group .cnt{{color:var(--blue)}}
 .nav-repo{{display:flex;align-items:center;gap:7px;padding:4px 8px;border-radius:6px;font-size:12.5px;color:var(--ink)}} .nav-repo:hover{{background:var(--panel2);text-decoration:none}}
 .dot{{width:8px;height:8px;border-radius:50%;flex:0 0 8px}} .dot-high{{background:var(--red)}} .dot-medium{{background:var(--yellow)}} .dot-low{{background:var(--green)}} .dot-none,.dot-empty{{background:#484f58}} .dot-consumer{{background:var(--blue)}}
 /* main */
 .main{{flex:1;min-width:0;padding:32px 40px 90px;max-width:1040px}}
 header h1{{font-size:26px;letter-spacing:-.3px}} header .tag{{color:var(--muted);font-size:14px;margin-top:4px}}
 .stats{{display:flex;gap:26px;margin:22px 0}} .stat .num{{font-size:26px;font-weight:800;color:var(--blue)}} .stat .lbl{{font-size:12px;color:var(--muted)}}
 h2{{font-size:19px;margin:34px 0 12px;padding-bottom:7px;border-bottom:1px solid var(--line)}}
 .group-h{{color:var(--blue)}}
 .callout{{background:linear-gradient(180deg,var(--panel2),var(--panel));border:1px solid var(--line);border-left:4px solid var(--green);border-radius:11px;padding:14px 18px;margin:14px 0;font-size:14px}}
 /* security */
 .sec{{background:var(--panel);border:1px solid var(--line);border-radius:11px;padding:8px;margin:12px 0;list-style:none}}
 .sec li{{padding:12px 14px;margin:5px 0;background:var(--panel2);border-radius:8px;border-left:4px solid var(--muted);color:var(--ink);font-size:14px}}
 .sec li.sev-critical{{border-left-color:var(--red)}} .sec li.sev-high{{border-left-color:#f0883e}} .sec li.sev-medium{{border-left-color:var(--yellow)}}
 .sev-badge{{display:inline-block;font-size:10px;font-weight:700;padding:2px 8px;border-radius:5px;margin-right:8px;vertical-align:middle;color:#fff}}
 .sev-badge.sev-critical{{background:var(--red)}} .sev-badge.sev-high{{background:#c2410c}} .sev-badge.sev-medium{{background:var(--yellow);color:#141414}}
 .vtag{{font-size:10px;font-weight:700;padding:1px 7px;border-radius:999px;margin-left:6px}} .vtag-yes{{background:rgba(63,185,80,.15);color:var(--green);border:1px solid #2a5}} .vtag-no{{background:#21262d;color:var(--muted);border:1px solid var(--line)}}
 .sec-note{{font-size:12px;color:var(--muted);margin-top:3px;margin-left:2px}}
 .sec code{{background:var(--code);color:#e6edf3;border:1px solid var(--line)}}
 /* repo cards */
 details.repo{{background:var(--panel);border:1px solid var(--line);border-radius:11px;margin:10px 0;overflow:hidden}}
 details.repo[open]{{border-color:var(--blue)}}
 details.repo>summary{{list-style:none;cursor:pointer;padding:13px 16px;display:flex;align-items:center;gap:10px;flex-wrap:wrap;user-select:none}}
 details.repo>summary::-webkit-details-marker{{display:none}}
 .chev{{color:var(--muted);transition:transform .15s;font-size:12px}} details.repo[open] .chev{{transform:rotate(90deg)}}
 .repo-name{{font-weight:700;font-size:15px}} .repo-meta{{color:var(--muted);font-size:12.5px;margin-left:auto}}
 .badge{{font-size:10.5px;font-weight:700;padding:2px 8px;border-radius:999px}}
 .badge-high{{background:var(--red);color:#fff}} .badge-medium{{background:var(--yellow);color:#000}} .badge-low{{background:var(--green);color:#fff}} .badge-none,.badge-empty{{background:#30363d;color:var(--muted)}} .badge-consumer{{background:#1f6feb;color:#fff}}
 .repo-body{{padding:4px 20px 18px;border-top:1px solid var(--line)}} .desc{{color:var(--muted);font-size:13.5px;margin:12px 0}}
 details.sub{{margin:10px 0;border:1px solid var(--line);border-radius:8px}} details.sub>summary{{cursor:pointer;padding:8px 12px;font-size:13px;font-weight:600;color:var(--blue)}} details.sub .md{{padding:0 14px 12px}}
 /* rendered markdown */
 .md{{font-size:13.5px}} .md h1{{font-size:19px;margin:14px 0 8px}} .md h2{{font-size:16px;border:none;margin:16px 0 6px;color:var(--ink)}} .md h3{{font-size:14px;color:var(--green);margin:12px 0 4px}} .md h4{{font-size:13px;color:var(--muted);margin:9px 0 3px}}
 .md p,.md li{{margin:5px 0}} .md ul,.md ol{{margin:6px 0 6px 22px}}
 .md pre{{background:var(--code);border:1px solid var(--line);border-radius:8px;padding:12px;overflow:auto;margin:8px 0}} .md pre code{{border:none;background:none;padding:0}}
 .md table{{border-collapse:collapse;width:100%;margin:10px 0;font-size:12.5px}} .md th,.md td{{border:1px solid var(--line);padding:6px 9px;text-align:left}} .md th{{background:var(--panel2)}}
 .md hr{{border:0;border-top:1px solid var(--line);margin:14px 0}}
 .foot{{color:var(--muted);font-size:12px;margin-top:40px;padding-top:14px;border-top:1px solid var(--line)}}
 .hidden{{display:none!important}}
 @media(max-width:820px){{.side{{display:none}} .main{{padding:22px 16px 80px}} .repo-meta{{margin-left:0;width:100%}}}}
</style></head>
<body>
<nav class="side">
  <h1>🔥 Nickl / Pyromart</h1><div class="sub">API Audit &amp; Documentation · 20 repos</div>
  <input id="filter" placeholder="Filter repos…" oninput="flt()">
  <div class="fbtns"><button onclick="setAll(true)">Expand all</button><button onclick="setAll(false)">Collapse all</button></div>
  {nav}
</nav>
<main class="main">
  <header id="overview">
    <h1>🔥 Pyromartinc / Nickl — API Audit Report</h1>
    <div class="tag">Complete API-endpoint audit + documentation for all 20 repositories in the client's GitHub org · Confer Solutions</div>
  </header>
  <div class="stats">{stats}</div>
  <div class="callout"><b>What this is.</b> An endpoint-level audit of the Nickl / Pyromart codebase: a CS-Cart PHP e-commerce core with 4 API surfaces, three Express/Prisma apps, a Django products API, seven React-Native apps that consume the Smart API, and several dashboards. Click any repository below to expand its full audit. Security findings marked <span class="vtag vtag-yes">✔ VERIFIED</span> were re-checked against the actual source on the analysis host.</div>

  <h2 id="security">Security &amp; Verification</h2>
  <ul class="sec">{security}</ul>
  <div class="callout"><b>Source verification.</b> The flagship findings were confirmed against the real client source (not just inferred from docs): the <code>let_me_2332jsd</code> admin backdoor exists in <code>pyromart/admin.php</code>; the Stripe test key appears in 4 Nickl.IQ files; <code>CORS origin:*</code> is set in <code>AEP-TFG/server/app.ts</code>; and <code>api.php</code>/<code>sapi.php</code>/<code>.htaccess</code> + the <code>ec_smart_app</code> entity set (33) are present as documented. Secret <em>values</em> were never extracted.</div>

  <h2 id="review">Review &amp; Score</h2>
  <div class="md review">{review}</div>

  {sections}

  <div class="foot">Compiled by Confer Solutions · single-file interactive report · source: <code>ConferInc/nickl-api-docs</code>. Original per-repo work by Prometheus + Orion.</div>
</main>
<script>
function flt(){{var q=document.getElementById('filter').value.toLowerCase();
  document.querySelectorAll('details.repo').forEach(function(d){{var m=d.dataset.name.indexOf(q)>-1;d.classList.toggle('hidden',!m);}});
  document.querySelectorAll('.nav-repo').forEach(function(a){{var m=a.dataset.name.indexOf(q)>-1;a.classList.toggle('hidden',!m);}});}}
function setAll(o){{document.querySelectorAll('details.repo').forEach(function(d){{d.open=o;}});}}
document.querySelectorAll('.nav-repo').forEach(function(a){{a.addEventListener('click',function(){{var t=document.querySelector(a.getAttribute('href'));if(t)t.open=true;}});}});
if(location.hash){{var t=document.querySelector(location.hash);if(t&&t.tagName=='DETAILS')t.open=true;}}
</script>
</body></html>'''

if __name__ == "__main__":
    out = os.path.join(ROOT, "report.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(render())
    print("wrote", out, os.path.getsize(out), "bytes")
