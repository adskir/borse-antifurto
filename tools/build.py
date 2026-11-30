# -*- coding: utf-8 -*-
"""Genera le pagine statiche del sito. Uso: python3 tools/build.py (dalla radice del repo)."""
import json, os, html, datetime
from urllib.parse import quote
from content import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = {s["slug"]: s for s in SERVICES}
NOINDEX = True  # bozza: togliere quando il sito va online sul dominio definitivo
TODAY = datetime.date.today().isoformat()

WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm4.5 12.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'

def e(t): return html.escape(t, quote=True)
def wa(msg): return f"https://wa.me/{WA}?text={quote(msg)}"

def head(title, desc, path, ld):
    url = BASE + path
    robots = '<meta name="robots" content="noindex, nofollow">\n' if NOINDEX else ''
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    return f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0c0d0f">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/barlow-condensed-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/manrope-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
<meta property="og:type" content="website">
<meta property="og:locale" content="it_IT">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
{lds}</head>
<body>
'''

def header(active=""):
    drop = "".join(f'<a href="/{s["slug"]}/"{" aria-current=\"page\"" if active==s["slug"] else ""}>{e(s["name"])}<small>{e(s["short"])}</small></a>' for s in SERVICES)
    return f'''<div class="top" id="top">
<p class="draft">Bozza realizzata da <a href="https://clickbari.it" target="_blank" rel="noopener">ClickBari</a>. Testi e foto da confermare.</p>
<header class="hdr">
  <div class="wrap hdr-in">
    <a class="logo" href="/" aria-label="{BRAND}, pagina iniziale"><span class="logo-mk">{MARK}</span><span class="logo-txt">Bari<br>Car Care</span></a>
    <nav class="nav" id="nav" aria-label="Menu principale">
      <details><summary>Servizi</summary><div class="drop">{drop}</div></details>
      <a href="/#come-funziona">Come funziona</a>
      <a href="/#zone">Zone</a>
      <a href="/#domande">Domande</a>
      <a class="btn btn-accent btn-sm" href="/preventivo/"{" aria-current=\"page\"" if active=="preventivo" else ""}>Chiedi un preventivo</a>
    </nav>
    <button class="burger" id="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="Apri il menu"><span></span><span></span><span></span></button>
  </div>
</header>
</div>
<main id="main">
'''

def footer():
    svc = "".join(f'<li><a href="/{s["slug"]}/">{e(s["name"])}</a></li>' for s in SERVICES)
    return f'''</main>
<footer class="ftr">
  <div class="wrap">
    <div class="ftr-grid">
      <div>
        <a class="logo" href="/"><span class="logo-mk">{MARK}</span><span class="logo-txt">Bari<br>Car Care</span></a>
        <p style="margin-top:16px;max-width:36ch">Car detailing, pellicole e servizi per l'auto a Bari e provincia, con specialisti per ogni lavoro.</p>
        <p><a href="{wa('Ciao, vorrei un preventivo')}" target="_blank" rel="noopener">WhatsApp {WA_TXT}</a></p>
      </div>
      <div><h4>Servizi</h4><ul>{svc}</ul></div>
      <div><h4>Info</h4><ul>
        <li><a href="/preventivo/">Chiedi un preventivo</a></li>
        <li><a href="/#come-funziona">Come funziona</a></li>
        <li><a href="/#zone">Zone servite</a></li>
        <li><a href="/privacy/">Privacy e cookie</a></li>
      </ul></div>
    </div>
    <div class="ftr-bot"><span>© {datetime.date.today().year} {BRAND} · [Ragione sociale e P.IVA]</span><span>Sito realizzato da <a href="https://clickbari.it" target="_blank" rel="noopener">ClickBari</a></span></div>
  </div>
</footer>
<a class="wa" href="{wa('Ciao, vorrei un preventivo')}" target="_blank" rel="noopener" aria-label="Scrivici su WhatsApp">{WA_SVG}</a>
<div class="cookie" id="cookie" role="region" aria-label="Informativa cookie"><p>Usiamo solo cookie tecnici: niente statistiche, pubblicità o tracciamento. <a href="/privacy/#cookie">Dettagli</a></p><button type="button" id="cookie-ok">Ho capito</button></div>
<script src="/assets/main.js" defer></script>
</body>
</html>
'''

def org():
    return {"@type": "AutomotiveBusiness", "@id": BASE + "/#org", "name": BRAND, "url": BASE + "/",
            "areaServed": [{"@type": "City", "name": c} for c in ZONE[:8]] + [{"@type": "AdministrativeArea", "name": "Città metropolitana di Bari"}],
            "telephone": "+" + WA, "priceRange": "€€"}

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p} for i, (n, p) in enumerate(items)]}

def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def faq_html(faq, open_first=True):
    out = ""
    for i, (q, a) in enumerate(faq):
        out += f'<details{" open" if (i == 0 and open_first) else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>\n'
    return f'<div class="faq">{out}</div>'

def steps_html(steps):
    li = "".join(f"<li><b>{e(t)}</b><span>{e(d)}</span></li>" for t, d in steps)
    return f'<ol class="steps" style="--n:{len(steps)}">{li}</ol>'

def cta(title="Mandaci due foto", text="Ti rispondiamo con cosa si può fare e quanto costa. Il preventivo è gratuito.", msg="Ciao, vorrei un preventivo"):
    return f'''<section class="cta"><div class="wrap cta-in"><div><h2>{e(title)}</h2><p>{e(text)}</p></div>
<a class="btn" href="{wa(msg)}" target="_blank" rel="noopener">{WA_SVG}Scrivici su WhatsApp</a></div></section>
'''

def write(path, content):
    d = os.path.join(ROOT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)

TINT = '''<div class="tint" aria-label="Simulatore oscuramento vetri">
  <div class="tint-stage" id="tintStage" style="--vlt:.2">
    <svg class="car" viewBox="0 0 600 300" aria-hidden="true">
      <defs>
        <linearGradient id="body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#565d67"/><stop offset="1" stop-color="#1f2328"/></linearGradient>
        <linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9e4ec"/><stop offset="1" stop-color="#8fa6b8"/></linearGradient>
      </defs>
      <path d="M40 210 C40 175 70 160 120 152 L190 100 C210 86 235 80 262 80 L392 80 C420 80 440 88 458 104 L510 150 C545 156 566 172 566 200 L566 222 C566 232 558 238 548 238 L52 238 C44 238 40 232 40 224 Z" fill="url(#body)"/>
      <path d="M200 148 L238 104 C246 96 254 93 266 93 L318 93 L318 148 Z" fill="url(#sky)"/>
      <path d="M332 148 L332 93 L390 93 C404 93 414 97 424 106 L470 148 Z" fill="url(#sky)"/>
      <g fill="#3b4048"><rect x="276" y="112" width="20" height="26" rx="6"/><rect x="420" y="118" width="18" height="24" rx="6"/><path d="M262 148 L270 130 L300 130 L304 148 Z"/></g>
      <g class="film"><path d="M332 148 L332 93 L390 93 C404 93 414 97 424 106 L470 148 Z"/></g>
      <path d="M60 176 L560 176" stroke="#3a3f46" stroke-width="2"/>
      <circle cx="160" cy="238" r="42" fill="#0b0c0e"/><circle cx="160" cy="238" r="22" fill="#3a3f46"/>
      <circle cx="462" cy="238" r="42" fill="#0b0c0e"/><circle cx="462" cy="238" r="22" fill="#3a3f46"/>
    </svg>
    <div class="tint-read" aria-live="polite"><b id="vltVal">20%</b><span id="vltTxt">Privacy alta, si vede bene di giorno</span></div>
  </div>
  <div class="tint-ctrl" role="radiogroup" aria-label="Gradazione della pellicola">
    <button type="button" role="radio" aria-checked="false" data-v="0.05" data-t="Effetto limousine, massima privacy">5%</button>
    <button type="button" role="radio" aria-checked="true" data-v="0.2" data-t="Privacy alta, si vede bene di giorno">20%</button>
    <button type="button" role="radio" aria-checked="false" data-v="0.3" data-t="Equilibrio tra privacy e luce">30%</button>
    <button type="button" role="radio" aria-checked="false" data-v="0.5" data-t="Leggero, ferma soprattutto calore e UV">50%</button>
  </div>
  <p class="tint-note">Il vetro anteriore resta trasparente, come prevede la legge. La percentuale indica quanta luce passa: più è bassa, più il vetro è scuro.</p>
</div>'''

CMP = '''<div class="cmp-wrap"><table class="cmp">
<thead><tr><th></th><th>Sigillante</th><th>Ceramico</th><th>PPF</th></tr></thead>
<tbody>
<tr><th>Cos'è</th><td>Protezione liquida leggera</td><td>Rivestimento duro a base di silice</td><td>Pellicola trasparente spessa</td></tr>
<tr><th>Durata</th><td>Mesi</td><td>Anni, in base al prodotto</td><td>Anni</td></tr>
<tr><th>Contro sassi e urti</th><td>No</td><td>No</td><td>Sì</td></tr>
<tr><th>Lavaggio più facile</th><td>Sì</td><td>Molto</td><td>Sì</td></tr>
<tr><th>Ideale per</th><td>Mantenere una lucidatura</td><td>Tutta la carrozzeria</td><td>Frontale e zone esposte</td></tr>
</tbody></table></div>'''

# ---------------- HOME ----------------
def car_top():
    hs = "".join(f'<g class="hs" data-z="{f["id"]}" transform="translate({f["x"]} {f["y"]})" tabindex="0" role="button" aria-label="{e(f["zone"])}"><circle class="ring" r="20"/><circle class="dot" r="9"/></g>' for f in FINDER)
    return f'''<svg viewBox="0 0 360 620" role="group" aria-label="Auto vista dall'alto: tocca una zona">
  <path d="M180 18c58 0 92 14 104 46 10 28 12 70 12 120v250c0 56-2 92-12 118-12 32-46 50-104 50s-92-18-104-50c-10-26-12-62-12-118V184c0-50 2-92 12-120C88 32 122 18 180 18z" fill="#2a2f36"/>
  <path d="M180 30c50 0 80 12 90 40 8 24 10 62 10 110v256c0 52-2 84-10 106-10 26-40 40-90 40s-80-14-90-40c-8-22-10-54-10-106V180c0-48 2-86 10-110 10-28 40-40 90-40z" fill="none" stroke="#3a4048" stroke-width="2"/>
  <path d="M88 40c8-6 22-10 34-10l-6 22c-12 2-22 6-30 12z" fill="#d9e4ec" opacity=".75"/>
  <path d="M272 40c-8-6-22-10-34-10l6 22c12 2 22 6 30 12z" fill="#d9e4ec" opacity=".75"/>
  <path d="M104 196c22-16 50-24 76-24s54 8 76 24l-10 52c-20-8-42-12-66-12s-46 4-66 12z" fill="#5d7183"/>
  <rect x="112" y="258" width="136" height="150" rx="16" fill="#1d2126" stroke="#3a4048" stroke-width="2"/>
  <path d="M116 420c20 8 42 12 64 12s44-4 64-12l8 44c-22 12-46 18-72 18s-50-6-72-18z" fill="#5d7183"/>
  <path d="M64 214l-26-8c-6-2-8 10-2 13l28 10z" fill="#2a2f36"/><path d="M296 214l26-8c6-2 8 10 2 13l-28 10z" fill="#2a2f36"/>
  <line x1="66" y1="300" x2="96" y2="300" stroke="#3a4048" stroke-width="2"/><line x1="264" y1="300" x2="294" y2="300" stroke="#3a4048" stroke-width="2"/>
  <path d="M96 580c6 8 16 12 28 14M264 580c-6 8-16 12-28 14" stroke="#ff5a1f" stroke-width="5" stroke-linecap="round" fill="none" opacity=".8"/>
  {hs}
</svg>'''

def finder_data():
    return {f["id"]: {"zone": f["zone"], "title": f["title"], "text": f["text"],
                      "links": [{"href": f"/{l}/", "name": S[l]["name"], "short": S[l]["short"]} for l in f["links"]]} for f in FINDER}

def build_home():
    f0 = FINDER[1]
    links0 = "".join(f'<li><a href="/{l}/">{e(S[l]["name"])}<span>{e(S[l]["short"])}</span></a></li>' for l in f0["links"])
    svc = "".join(f'<a href="/{s["slug"]}/"><b>{e(s["name"])}</b><span>{e(s["short"])}</span><i aria-hidden="true"></i></a>' for s in SERVICES)
    zone = "".join(f"<li>{e(z)}</li>" for z in ZONE)
    ld = [{"@context": "https://schema.org", **org(), "description": "Car detailing, oscuramento vetri, lucidatura, trattamento ceramico, PPF, wrapping e altri servizi per l'auto a Bari e provincia.",
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Servizi", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f"{BASE}/{s['slug']}/"}} for s in SERVICES]}},
          faq_ld(HOME_FAQ)]
    out = head(f"Car detailing a Bari · lucidatura, vetri, ceramico, PPF | {BRAND}",
               "Car detailing a Bari e provincia: oscuramento vetri, lucidatura, trattamento ceramico, PPF, wrapping, pulizia interni, levabolli. Preventivo gratuito su WhatsApp.",
               "/", ld) + header()
    out += f'''<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <h1>Car detailing a Bari<span>e servizi per l'auto</span></h1>
      <p class="lead">Vetri oscurati, vernice lucidata e protetta, interni puliti, bolli tolti senza verniciare. Uno specialista per ogni lavoro, a Bari e provincia.</p>
      <div class="hero-act">
        <a class="btn btn-accent" href="/preventivo/">Chiedi un preventivo</a>
        <a class="btn btn-ghost" href="{wa('Ciao, vorrei un preventivo')}" target="_blank" rel="noopener">{WA_SVG}WhatsApp</a>
      </div>
    </div>
    <div class="finder" id="finder">
      {car_top()}
      <div class="f-card" aria-live="polite">
        <p class="f-zone" id="fZone">{e(f0["zone"])}</p>
        <h3 id="fTitle">{e(f0["title"])}</h3>
        <p id="fText">{e(f0["text"])}</p>
        <ul class="f-links" id="fLinks">{links0}</ul>
        <p class="f-hint">Tocca un punto dell'auto per vedere cosa si può fare.</p>
      </div>
    </div>
  </div>
</section>
<script type="application/json" id="finderData">{json.dumps(finder_data(), ensure_ascii=False)}</script>

<section class="sec sec-line" id="servizi">
  <div class="wrap">
    <div class="sec-hd"><h2>Servizi per l'auto a Bari</h2><p class="muted">Ogni lavoro ha la sua pagina: cosa risolve, come si fa, quanto dura e le domande più frequenti.</p></div>
    <div class="svc-list">{svc}</div>
  </div>
</section>

<section class="sec sec-paper" id="come-funziona">
  <div class="wrap">
    <div class="sec-hd"><h2>Come funziona</h2><p class="lead">Scrivi una volta, al resto pensiamo noi. Il preventivo è gratuito e non ti impegna.</p></div>
    {steps_html([("Foto e richiesta","Mandaci auto, servizio e qualche foto su WhatsApp o con il modulo."),("Preventivo","Ti diciamo cosa si può fare, con quale specialista e quanto costa."),("Appuntamento","Fissi giorno e ora; per alcuni lavori anche a domicilio.")])}
  </div>
</section>

<section class="sec" id="zone">
  <div class="wrap two">
    <div><h2>Bari e provincia</h2><p class="lead">Lavoriamo in città e nei comuni intorno. Se il tuo comune non è nella lista, scrivici lo stesso.</p></div>
    <ul class="zone">{zone}</ul>
  </div>
</section>

<section class="sec sec-line" id="domande">
  <div class="wrap two">
    <h2>Domande frequenti</h2>
    {faq_html(HOME_FAQ)}
  </div>
</section>
''' + cta() + footer()
    write("/", out)

# ---------------- SERVIZI ----------------
def build_service(s):
    path = f"/{s['slug']}/"
    msg = f"Ciao, vorrei un preventivo per: {s['name']}"
    if s.get("widget") == "tint":
        side = TINT
    elif s.get("img"):
        side = f'<figure class="pic" style="margin:0"><img src="/assets/img/{s["img"][0]}" alt="{e(s["img"][1])}" width="1000" height="750"><figcaption>[Foto di esempio, da sostituire con lavori veri]</figcaption></figure>'
    else:
        t, items = s["box"]
        side = '<div class="badge-box"><h3>' + e(t) + '</h3><ul>' + "".join(f"<li>{e(i)}</li>" for i in items) + '</ul></div>'
    facts = "".join(f"<div><b>{e(b)}</b><span>{e(t)}</span></div>" for b, t in s["facts"])
    body = ""
    for h, txt in s["body"]:
        body += f"<h2>{e(h)}</h2>" + (CMP if txt == "__CMP__" else txt)
    box_html = ""
    if s.get("widget") == "tint" or s.get("img"):
        t, items = s["box"]
        box_html = '<div class="badge-box" style="background:transparent"><h3>' + e(t) + '</h3><ul>' + "".join(f"<li>{e(i)}</li>" for i in items) + '</ul></div>'
    rel = "".join(f'<a href="/{r}/">{e(S[r]["name"])}</a>' for r in s["rel"])
    ld = [{"@context": "https://schema.org", "@type": "Service", "name": f"{s['name']} a Bari", "serviceType": s["name"],
           "description": s["desc"], "url": BASE + path, "areaServed": {"@type": "City", "name": "Bari"}, "provider": {"@id": BASE + "/#org", **org()}},
          crumbs_ld([("Home", "/"), (s["name"], path)]), faq_ld(s["faq"])]
    out = head(s["title"], s["desc"], path, ld) + header(s["slug"])
    out += f'''<section class="phero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Percorso"><a href="/">Home</a><span aria-hidden="true">/</span><span>{e(s["name"])}</span></nav>
    <div class="phero-grid">
      <div>
        <h1>{e(s["h1"])}<span>{e(s["h1s"])}</span></h1>
        <p class="lead">{e(s["lead"])}</p>
        <div class="hero-act">
          <a class="btn btn-accent" href="{wa(msg)}" target="_blank" rel="noopener">{WA_SVG}Preventivo su WhatsApp</a>
          <a class="btn btn-ghost" href="/preventivo/?s={s["slug"]}">Modulo di richiesta</a>
        </div>
        <div class="facts">{facts}</div>
      </div>
      {side}
    </div>
  </div>
</section>

<section class="sec sec-paper">
  <div class="wrap two">
    <div class="prose">{body}</div>
    <div>{box_html}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-hd"><h2>Come si svolge il lavoro</h2><p class="muted">Dalla prima foto alla consegna dell'auto.</p></div>
    {steps_html(s["steps"])}
  </div>
</section>

<section class="sec sec-line">
  <div class="wrap two">
    <div><h2>Domande su {e(s["name"].lower())}</h2><p class="muted">Non trovi la risposta? Scrivici su WhatsApp.</p></div>
    {faq_html(s["faq"])}
  </div>
</section>

<section class="sec sec-paper" style="padding:64px 0">
  <div class="wrap"><h2 style="font-size:32px">Ti può interessare anche</h2><div class="rel">{rel}</div></div>
</section>
''' + cta(f"Preventivo per {s['name'].lower()}", "Mandaci marca, modello e qualche foto. Ti rispondiamo con cosa si può fare e quanto costa.", msg) + footer()
    write(path, out)

# ---------------- PREVENTIVO ----------------
def build_quote():
    opts = "".join(f'<option value="{s["slug"]}">{e(s["name"])}</option>' for s in SERVICES)
    zone = "".join(f'<option>{e(z)}</option>' for z in ZONE)
    out = head(f"Preventivo car detailing a Bari | {BRAND}", "Chiedi un preventivo gratuito per oscuramento vetri, lucidatura, ceramico, PPF, wrapping, pulizia interni o levabolli a Bari e provincia.",
               "/preventivo/", [crumbs_ld([("Home", "/"), ("Preventivo", "/preventivo/")])]) + header("preventivo")
    out += f'''<section class="phero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Percorso"><a href="/">Home</a><span aria-hidden="true">/</span><span>Preventivo</span></nav>
    <div class="phero-grid" style="align-items:start">
      <div>
        <h1>Chiedi un preventivo<span>Gratuito e senza impegno</span></h1>
        <p class="lead">Compila il modulo oppure scrivici su WhatsApp, dove puoi mandare anche le foto. Ti rispondiamo con cosa si può fare, con quale specialista e quanto costa.</p>
        <div class="hero-act"><a class="btn btn-ghost" href="{wa('Ciao, vorrei un preventivo')}" target="_blank" rel="noopener">{WA_SVG}WhatsApp {WA_TXT}</a></div>
        <div style="margin-top:40px">{steps_html([("Richiesta","Servizio, auto e zona."),("Risposta","Prezzo e tempi."),("Appuntamento","Quando ti va bene.")])}</div>
      </div>
      <form class="form" id="quote" action="{FORMSPREE}" method="POST">
        <input type="hidden" name="_subject" value="Nuova richiesta: Bari Car Care">
        <div class="hp" aria-hidden="true"><label>Lascia vuoto<input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
        <label>Servizio<select name="servizio" id="q-svc" required>{opts}<option value="altro">Altro / non so</option></select></label>
        <div class="row">
          <label>Auto (marca e modello)<input name="auto" required placeholder="Es. Audi A3 2020"></label>
          <label>Comune<select name="comune">{zone}<option>Altro</option></select></label>
        </div>
        <div class="row">
          <label>Nome<input name="nome" required autocomplete="name"></label>
          <label>Telefono<input name="telefono" type="tel" required autocomplete="tel"></label>
        </div>
        <label>Note<textarea name="note" rows="3" placeholder="Es. solo vetri posteriori, gradazione 20%"></textarea></label>
        <label class="consent"><input type="checkbox" name="consenso" value="si" required><span>Acconsento a inoltrare la richiesta allo specialista che eseguirà il lavoro, come spiegato nella <a href="/privacy/">privacy</a>.</span></label>
        <button class="btn btn-accent" type="submit">Invia la richiesta</button>
        <p class="form-status" id="q-status" role="status" aria-live="polite"></p>
        <p class="form-note">Usiamo i tuoi dati solo per rispondere a questa richiesta.</p>
      </form>
    </div>
  </div>
</section>
''' + footer()
    write("/preventivo/", out)

# ---------------- PRIVACY ----------------
def build_privacy():
    out = head(f"Privacy e cookie | {BRAND}", "Come trattiamo i dati di chi chiede un preventivo e quali cookie usa il sito.", "/privacy/", []) + header()
    out += f'''<section class="sec" style="padding-top:56px"><div class="wrap prose">
<h1 style="font-size:clamp(40px,5vw,64px)">Privacy e cookie</h1>
<p class="muted">Ultimo aggiornamento: {TODAY}</p>
<p>Questa informativa spiega come trattiamo i dati di chi visita il sito e di chi chiede un preventivo, ai sensi del Regolamento (UE) 2016/679 (GDPR).</p>
<h2>Titolare del trattamento</h2><p>{BRAND}, [ragione sociale, indirizzo e P.IVA]. Contatto: WhatsApp {WA_TXT}.</p>
<h2>Dati raccolti</h2><ul><li><strong>Modulo di preventivo:</strong> servizio, auto, comune, nome, telefono, note.</li><li><strong>WhatsApp:</strong> i messaggi e le foto che scegli di mandarci.</li><li><strong>Dati tecnici:</strong> l'hosting registra indirizzo IP, data e pagina richiesta, per sicurezza.</li></ul>
<h2>Finalità e base giuridica</h2><p>Usiamo i dati per risponderti e preparare il preventivo (art. 6.1.b GDPR). Non facciamo marketing e non profiliamo i visitatori.</p>
<h2>Destinatari</h2><ul><li><strong>Specialisti partner:</strong> per eseguire il lavoro inoltriamo la tua richiesta (nome, telefono, auto, servizio, note) allo specialista o all'officina che lo svolge, solo con il tuo consenso dato nel modulo o nella chat. [Elenco dei partner da aggiungere.]</li><li><strong>Formspree</strong> (USA): riceve i dati del modulo e ce li inoltra via email, con clausole contrattuali standard.</li><li><strong>Netlify</strong> (USA): hosting del sito.</li><li><strong>WhatsApp / Meta</strong>, solo se scegli di scriverci lì.</li></ul>
<p>Non vendiamo i tuoi dati e non li usiamo per pubblicità.</p>
<h2 id="cookie">Cookie</h2><p>Il sito usa solo strumenti tecnici. L'unica informazione salvata nel browser (localStorage) è la conferma di aver letto l'avviso sui cookie. Font e immagini sono sul nostro server: aprire il sito non invia dati a Google Fonts o ad altri servizi. Per questo non serve il consenso, l'avviso è solo informativo. Se aggiungeremo statistiche o contenuti di terze parti chiederemo prima il consenso.</p>
<h2>Conservazione</h2><p>Le richieste si conservano per il tempo necessario a rispondere e a svolgere il lavoro, e comunque non oltre 24 mesi.</p>
<h2>I tuoi diritti</h2><p>Puoi chiedere accesso, rettifica, cancellazione, limitazione, portabilità od opporti al trattamento scrivendoci su WhatsApp. Puoi anche presentare reclamo al <a href="https://www.garanteprivacy.it" target="_blank" rel="noopener">Garante per la protezione dei dati personali</a>.</p>
</div></section>
''' + footer()
    write("/privacy/", out)

def build_sitemap():
    urls = ["/"] + [f"/{s['slug']}/" for s in SERVICES] + ["/preventivo/", "/privacy/"]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(xml)

if __name__ == "__main__":
    build_home()
    for s in SERVICES: build_service(s)
    build_quote(); build_privacy(); build_sitemap()
    print("ok", 3 + len(SERVICES), "pagine")
