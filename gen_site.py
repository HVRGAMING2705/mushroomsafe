import json
m = json.load(open("model.json")); met = m["metrics"]
acc = met["cv_accuracy"]; auc = met["cv_auc"]
W = json.dumps({"means": m["means"], "stds": m["stds"], "coef": m["coef"],
                "intercept": m["intercept"], "classes": m["classes"]})
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MushroomSafe — Mushroom Edibility Classifier | AI/ML Project</title><meta name="description" content="MushroomSafe classifies a mushroom as Edible or Poisonous from cap diameter, cap colour brightness, odor strength, gill density, bruising, ring presence and stem thickness. Logistic regression trained on 1,000 synthetic mushroom records, running live in your browser.">
<link rel="canonical" href="https://mushroomsafe.vercel.app/"><meta property="og:title" content="MushroomSafe — Mushroom Edibility Classifier">
<meta property="og:description" content="Edible or poisonous? Classify a mushroom with a real trained ML model in your browser.">
<meta property="og:type" content="website"><meta property="og:url" content="https://mushroomsafe.vercel.app/">
<meta name="twitter:card" content="summary"><meta name="twitter:title" content="MushroomSafe — Mushroom Edibility Classifier">
<meta name="twitter:description" content="Logistic regression mushroom edibility classifier. Try the live demo.">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebApplication","name":"MushroomSafe","applicationCategory":"EducationalApplication","description":"Mushroom edibility classifier using logistic regression.","url":"https://mushroomsafe.vercel.app/"}}</script>
<style>body{{font-family:Arial,Helvetica,sans-serif;color:#000;background:#fff;max-width:720px;margin:0 auto;padding:24px;line-height:1.5}}label{{display:block;margin:12px 0 4px;font-weight:bold}}input,select{{width:100%;padding:10px;font-size:16px;border:1px solid #000;border-radius:4px;box-sizing:border-box}}button{{margin:16px 8px 0 0;padding:12px 24px;font-size:17px;background:#000;color:#fff;border:none;border-radius:4px;cursor:pointer}}#result{{margin-top:24px;padding:20px;border:2px solid #000;border-radius:8px;display:none}}#result b{{font-size:1.6em}}.note{{color:#333;font-size:.95em}}.warn{{border:2px solid #000;padding:12px;border-radius:8px;font-weight:bold}}code{{background:#f2f2f2;padding:2px 5px}}.grid{{display:grid;grid-template-columns:1fr 1fr;gap:0 20px}}.bar{{height:18px;background:#000;border-radius:4px;margin:4px 0 10px}}</style></head><body>
<h1>&#127812; MushroomSafe — Mushroom Edibility Classifier</h1>
<p class="note">A 2nd-year B.Tech AI/ML project by Vikranth Reddy. Logistic regression trained on 1,000 synthetic mushroom records classifies a mushroom as <b>Edible</b> or <b>Poisonous</b> from cap diameter, cap colour brightness, odor strength, gill density, bruising, ring presence and stem thickness. 5-fold CV accuracy: <b>{acc*100:.1f}%</b> (AUC {auc:.3f}) vs a 50% coin-flip baseline.</p>
<p class="warn">Educational demo only — training data is synthetic. Never eat a wild mushroom based on this model. Real identification needs an expert.</p>
<div class="grid"><label>Cap diameter (2&ndash;15 cm)<input type="number" min="2" max="15" step="0.1" id="f0" value="9"></label><label>Cap colour brightness (0 dull brown &ndash; 10 bright red/yellow)<input type="number" min="0" max="10" step="0.1" id="f1" value="2"></label><label>Odor strength (0 mild &ndash; 10 foul)<input type="number" min="0" max="10" step="0.1" id="f2" value="2"></label><label>Gill density (0&ndash;10)<input type="number" min="0" max="10" step="0.1" id="f3" value="6"></label><label>Bruises blue/black when cut?<select id="f4"><option value="0">No</option><option value="1">Yes</option></select></label><label>Ring on the stem?<select id="f5"><option value="0">No</option><option value="1">Yes</option></select></label><label>Stem thickness (0.3&ndash;3.5 cm)<input type="number" min="0.3" max="3.5" step="0.1" id="f6" value="2"></label></div>
<button onclick="show()">Classify Mushroom</button><button onclick="preset([9,2,2,6,0,0,2])">Try dull &amp; mild</button><button onclick="preset([7,9,8,4,1,1,1.1])">Try bright &amp; foul</button><button onclick="preset([8,4,4,5,0,1,1.6])">Try in-between</button>
<div id="result"></div>
<p class="note">How it works: inputs are standardised, the model computes one learned score, and a sigmoid turns it into a probability. Bright caps, foul odor, bruising and a stem ring push towards Poisonous; dull colour, mild smell and a thick stem push towards Edible. The same weights run here and in <code>train.py</code> — browser predictions match Python exactly.</p>
<p class="note">Source: <a href="https://github.com/HVRGAMING2705/mushroomsafe">github.com/HVRGAMING2705/mushroomsafe</a></p>
<script>const M={W};
function predict(v){{const z=v.map((x,i)=>(x-M.means[i])/M.stds[i]);const logits=M.coef.map((row,c)=>M.intercept[c]+row.reduce((s,w,i)=>s+w*z[i],0));const mx=Math.max(...logits);const e=logits.map(l=>Math.exp(l-mx));const t=e.reduce((a,b)=>a+b,0);return e.map(x=>x/t);}}
function vals(){{return [0,1,2,3,4,5,6].map(i=>parseFloat(document.getElementById('f'+i).value));}}
function preset(v){{v.forEach((x,i)=>document.getElementById('f'+i).value=x);show();}}
function show(){{const p=predict(vals());const best=p.indexOf(Math.max(...p));const r=document.getElementById('result');r.style.display='block';
const verdict=['Looks like the edible pattern — dull, mild and sturdy. Still, never eat a wild mushroom on a model\\'s say-so.','Warning signs — bright, foul-smelling or bruising. Leave this one alone.'][best];
let bars='';M.classes.forEach((c,i)=>{{bars+='<div>'+c+': '+(p[i]*100).toFixed(1)+'%</div><div class="bar" style="width:'+Math.max(1,p[i]*100)+'%"></div>';}});
r.innerHTML='<b>'+M.classes[best]+'</b> — '+(p[best]*100).toFixed(1)+'% confident<p>'+verdict+'</p>'+bars;}}
</script></body></html>"""
open("index.html", "w").write(html)
headers = [{"key": k, "value": v} for k, v in [
    ("Strict-Transport-Security", "max-age=63072000; includeSubDomains; preload"),
    ("X-Content-Type-Options", "nosniff"), ("X-Frame-Options", "SAMEORIGIN"),
    ("Referrer-Policy", "strict-origin-when-cross-origin"),
    ("Permissions-Policy", "camera=(), microphone=(), geolocation=()"),
    ("Cross-Origin-Opener-Policy", "same-origin"),
    ("Access-Control-Allow-Origin", "https://mushroomsafe.vercel.app"),
    ("Content-Security-Policy", "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; base-uri 'self'; frame-ancestors 'self'")]]
json.dump({"headers": [{"headers": headers, "source": "/(.*)"}]}, open("vercel.json", "w"), indent=1)
open("404.html", "w").write('<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>404 — MushroomSafe</title><meta name="robots" content="noindex"><link rel="canonical" href="https://mushroomsafe.vercel.app/404"></head><body style="font-family:Arial,sans-serif;color:#000;background:#fff;max-width:720px;margin:0 auto;padding:24px"><h1>404 — Page not found</h1><p><a href="https://mushroomsafe.vercel.app/">Back to MushroomSafe</a></p></body></html>')
open("robots.txt", "w").write("User-agent: *\nAllow: /\nSitemap: https://mushroomsafe.vercel.app/sitemap.xml\n")
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://mushroomsafe.vercel.app/</loc></url></urlset>\n')
open("README.md", "w").write(f"""# MushroomSafe — Mushroom Edibility Classifier

A 2nd-year B.Tech AI/ML project by Vikranth Reddy (Woxsen University).

Logistic regression (C=1.0) on standardized features — cap diameter (2-15 cm), cap colour brightness (0-10), odor strength (0-10), gill density (0-10), bruising (0/1), ring present (0/1), stem thickness (0.3-3.5 cm) — trained on 1,000 synthetic mushroom records (500 Edible, 500 Poisonous).

- 5-fold CV accuracy: {acc*100:.1f}% (AUC {auc:.3f}; coin-flip baseline: 50%)
- Live demo: https://mushroomsafe.vercel.app (runs fully in the browser — no backend)
- `train.py` trains the model and writes `model.json`; `index.html` applies the same weights in JavaScript.

**Educational demo only.** Training data is synthetic, built from common field-guide warning signs (bright cap, foul odor, bruising, stem ring). Never eat a wild mushroom based on this model — real identification needs an expert.
""")
print("site files written")
