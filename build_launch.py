#!/usr/bin/env python3
"""Generatore statico Rome Dream Home (stile Welcome Book), IT + EN.
Output: public-site/ (cartella pubblicabile)."""
import json, os, html, shutil, re
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "site")          # sorgenti statici (assets)
OUT = os.path.join(ROOT, "public-site")
DATA = json.load(open(os.path.join(ROOT, "data", "apartments.json")))
SITE = json.load(open(os.path.join(ROOT, "data", "site.json")))
WB = os.path.join(ROOT, "ref", "wb")
DOMAIN = SITE["domain"].rstrip("/")
C = SITE["contacts"]
E = html.escape

ZONES = {"it": DATA["zones"], "en": DATA["zones_en"]}
ALL = DATA["apartments"]
SHOW_HIDDEN = SITE.get("showHiddenApartments", False)
APTS = [a for a in ALL if SHOW_HIDDEN or not a.get("hidden")]
ORDER = ["navona-square", "babuino", "big-bufalo", "spanish-square", "bufalino", "giulio-cesare", "crystal-trevi", "shabby", "trevi-fountain", "via-della-frezza", "campo-marzio", "trastevere", "new-vatican", "borgo", "catone", "vatican-luxury", "ponte-milvio", "appartamento-18"]
APTS.sort(key=lambda a: ORDER.index(a["slug"]) if a["slug"] in ORDER else 99)

WORDS = {
 "it": {1:"uno",2:"due",3:"tre",4:"quattro",5:"cinque",6:"sei",7:"sette",8:"otto",9:"nove",10:"dieci",11:"undici",12:"dodici",13:"tredici",14:"quattordici",15:"quindici",16:"sedici",17:"diciassette",18:"diciotto",19:"diciannove",20:"venti"},
 "en": {1:"one",2:"two",3:"three",4:"four",5:"five",6:"six",7:"seven",8:"eight",9:"nine",10:"ten",11:"eleven",12:"twelve",13:"thirteen",14:"fourteen",15:"fifteen",16:"sixteen",17:"seventeen",18:"eighteen",19:"nineteen",20:"twenty"},
}
def word(n, lang, cap=False):
    w = WORDS[lang].get(n, str(n))
    return w.capitalize() if cap else w

T = {
"it": dict(
  nav_home="Home", nav_list="Appartamenti", nav_zones="Zone", nav_contact="Contatti", nav_label="Principale", menu="Menu",
  skip_lang="English", lang_label="Switch to English",
  hero_eyebrow="Appartamenti a Roma", hero_line="La vostra casa nella Città Eterna",
  hero_sub="{N} appartamenti tra centro storico, Vaticano e Ponte Milvio.",
  cta_discover="Scopri gli appartamenti", cta_contact="Contattaci",
  intro_h="Appartamenti di charme nel cuore di Roma",
  intro_p="Rome Dream Home accoglie i suoi ospiti dal 2020 in appartamenti curati, a pochi passi dai luoghi più belli di Roma. Palazzi d’epoca, travi in legno e interni luminosi, tra Piazza Navona, Fontana di Trevi, Piazza di Spagna e San Pietro.",
  stat_apts="Appartamenti", stat_zones="Zone di Roma", stat_since="Dal",
  zones_h="Le zone", zones_sub="Scegliete dove vivere Roma",
  feat_h="I nostri appartamenti", feat_sub="Una selezione delle nostre case", feat_all="Vedi tutti i {n} appartamenti",
  list_h="I nostri appartamenti", list_sub="{N} case a Roma, tra centro storico, Vaticano e Ponte Milvio",
  all="Tutti", filter_label="Filtra per zona", empty="Nessun appartamento in questa zona.",
  apt_one="appartamento", apt_many="appartamenti",
  contact_h="Prenota direttamente con noi", contact_p="Scriveteci o chiamateci per disponibilità e informazioni sui nostri appartamenti a Roma.",
  whatsapp="WhatsApp", phone="Telefono", support="Assistenza", email="Email", phone_wa="Telefono · WhatsApp",
  crumbs="Percorso", request="Richiedi disponibilità", photos_all="Tutte le {n} foto", open_photo="Apri foto {i}",
  the_apt="L’appartamento", services="Servizi", location="Posizione", rome="Roma", zone_of="zona",
  guests="ospiti", guests_l="Ospiti", room="camera", rooms="camere", Room="Camera", Rooms="Camere",
  bath="bagno", baths="bagni", Bath="Bagno", Baths="Bagni", beds="Letti",
  book="Prenota", book_now="Prenota", avail_h="Richiedi disponibilità",
  avail_p="Scriveteci le date del soggiorno e il numero di ospiti: vi rispondiamo con disponibilità e condizioni.",
  avail_wa="Chiedi su WhatsApp", avail_mail="Chiedi via email",
  wa_apt="Buongiorno, vorrei sapere la disponibilità dell’appartamento {name} a Roma. Date: ___ · Ospiti: ___",
  mail_subject="Richiesta disponibilità · {name}",
  mail_body="Buongiorno,\nvorrei sapere la disponibilità dell’appartamento {name} a Roma.\n\nDate: \nOspiti: \n\nGrazie",
  cin="CIN", same_zone="Nella stessa zona", photo="Foto", close="Chiudi", prev="Precedente", next="Successiva",
  prev_photo="Foto precedente", next_photo="Foto successiva",
  privacy="Privacy e cookie", legal_company="Ragione sociale", legal_vat="P. IVA",
  ph_name="Segnaposto", ph_street="Nome, foto e zona da inserire",
  t_home="Rome Dream Home · Appartamenti in affitto a Roma",
  d_home="Rome Dream Home: {n} appartamenti a Roma tra centro storico, Vaticano e Ponte Milvio. Contattateci direttamente per disponibilità e prenotazioni.",
  t_list="Appartamenti a Roma · Rome Dream Home",
  d_list="Tutti gli appartamenti di Rome Dream Home a Roma: {n} case nel centro storico, vicino al Vaticano e a Ponte Milvio.",
  t_apt="{name} · Appartamento a Roma, {zone} · Rome Dream Home",
  d_apt="{name}, appartamento Rome Dream Home in zona {zone}, Roma. {desc}",
  t_priv="Privacy e cookie · Rome Dream Home", d_priv="Informativa privacy e cookie del sito di Rome Dream Home.",
  t_404="Pagina non trovata · Rome Dream Home", d_404="La pagina richiesta non esiste.",
  nf_h="Pagina non trovata", nf_p="La pagina che cercate non esiste o è stata spostata.", nf_home="Torna alla home", nf_list="Vedi gli appartamenti",
  intro_alt="Soggiorno con libreria blu, appartamento Giuliana",
),
"en": dict(
  nav_home="Home", nav_list="Apartments", nav_zones="Areas", nav_contact="Contact", nav_label="Main", menu="Menu",
  skip_lang="Italiano", lang_label="Passa all’italiano",
  hero_eyebrow="Apartments in Rome", hero_line="Your home in the Eternal City",
  hero_sub="{N} apartments across the historic centre, the Vatican and Ponte Milvio.",
  cta_discover="Discover the apartments", cta_contact="Contact us",
  intro_h="Charming apartments in the heart of Rome",
  intro_p="Since 2020, Rome Dream Home has welcomed its guests in carefully kept apartments, a few steps from the most beautiful places in Rome. Period buildings, wooden beams and bright interiors, between Piazza Navona, the Trevi Fountain, Piazza di Spagna and St. Peter’s.",
  stat_apts="Apartments", stat_zones="Areas of Rome", stat_since="Since",
  zones_h="The areas", zones_sub="Choose where to experience Rome",
  feat_h="Our apartments", feat_sub="A selection of our homes", feat_all="See all {n} apartments",
  list_h="Our apartments", list_sub="{N} homes in Rome, across the historic centre, the Vatican and Ponte Milvio",
  all="All", filter_label="Filter by area", empty="No apartments in this area.",
  apt_one="apartment", apt_many="apartments",
  contact_h="Book directly with us", contact_p="Write or call us for availability and information about our apartments in Rome.",
  whatsapp="WhatsApp", phone="Phone", support="Support", email="Email", phone_wa="Phone · WhatsApp",
  crumbs="Breadcrumb", request="Request availability", photos_all="All {n} photos", open_photo="Open photo {i}",
  the_apt="The apartment", services="Amenities", location="Location", rome="Rome", zone_of="",
  guests="guests", guests_l="Guests", room="bedroom", rooms="bedrooms", Room="Bedroom", Rooms="Bedrooms",
  bath="bathroom", baths="bathrooms", Bath="Bathroom", Baths="Bathrooms", beds="Beds",
  book="Book", book_now="Book now", avail_h="Request availability",
  avail_p="Send us your dates and the number of guests: we will reply with availability and conditions.",
  avail_wa="Ask on WhatsApp", avail_mail="Ask by email",
  wa_apt="Hello, I would like to know the availability of the {name} apartment in Rome. Dates: ___ · Guests: ___",
  mail_subject="Availability request · {name}",
  mail_body="Hello,\nI would like to know the availability of the {name} apartment in Rome.\n\nDates: \nGuests: \n\nThank you",
  cin="CIN", same_zone="In the same area", photo="Photos", close="Close", prev="Previous", next="Next",
  prev_photo="Previous photo", next_photo="Next photo",
  privacy="Privacy & cookies", legal_company="Company", legal_vat="VAT",
  ph_name="Placeholder", ph_street="Name, photos and area to be added",
  t_home="Rome Dream Home · Apartments for rent in Rome",
  d_home="Rome Dream Home: {n} apartments in Rome across the historic centre, the Vatican and Ponte Milvio. Contact us directly for availability and bookings.",
  t_list="Apartments in Rome · Rome Dream Home",
  d_list="All Rome Dream Home apartments in Rome: {n} homes in the historic centre, near the Vatican and in Ponte Milvio.",
  t_apt="{name} · Apartment in Rome, {zone} · Rome Dream Home",
  d_apt="{name}, a Rome Dream Home apartment in the {zone} area, Rome. {desc}",
  t_priv="Privacy & cookies · Rome Dream Home", d_priv="Privacy and cookie notice of the Rome Dream Home website.",
  t_404="Page not found · Rome Dream Home", d_404="The requested page does not exist.",
  nf_h="Page not found", nf_p="The page you are looking for does not exist or has been moved.", nf_home="Back to home", nf_list="See the apartments",
  intro_alt="Living room with blue bookcase, Giuliana apartment",
),
}

def paths(lang):
    if lang == "it":
        return dict(home="/", list="/appartamenti/", apt="/appartamenti/{s}/", privacy="/privacy/")
    return dict(home="/en/", list="/en/apartments/", apt="/en/apartments/{s}/", privacy="/en/privacy/")

def other(lang): return "en" if lang == "it" else "it"

def name_of(a): return a["name"]
def desc_of(a, lang): return a["desc"] if lang == "it" else a.get("desc_en") or a["desc"]
def amen_of(a, lang): return a.get("amenities", []) if lang == "it" else a.get("amenities_en") or a.get("amenities", [])
def street_of(a):
    s = a.get("street") or ""
    return "Trastevere" if s.startswith("Trastevere") else s

# ---------- photos ----------
def photos_for(a):
    wb = a.get("wb")
    d = os.path.join(SRC, "assets", "img", "apt", wb or "")
    if not wb or not os.path.isdir(d):
        return []
    alts = {"it": {}, "en": {}}
    dj = os.path.join(WB, wb, "data.json")
    alt_file = os.path.join(ROOT, "data", "photo-alts.json")
    if os.path.exists(dj):
        photo_list = json.load(open(dj))["photos"]
    elif os.path.exists(alt_file):
        # testi alternativi estratti dai Welcome Book (solo descrizioni delle foto, nessun dato di accesso)
        photo_list = [{"src": k, "alt": v} for k, v in json.load(open(alt_file)).get(wb, {}).items()]
    else:
        photo_list = []
    if photo_list:
        for p in photo_list:
            k = p["src"].split("/")[-1]
            alts["it"][k] = p["alt"].get("it", "")
            alts["en"][k] = p["alt"].get("en", "")
    names = sorted(f[:-5] for f in os.listdir(d) if f.endswith(".webp") and not f.endswith("-sm.webp"))
    cov = a.get("cover")
    if cov in names:
        names.remove(cov); names.insert(0, cov)
    out = []
    for n in names:
        it = alts["it"].get(n) or f"{a['name']} – foto"
        en = alts["en"].get(n) or f"{a['name']} – photo"
        out.append({"name": n, "it": it, "en": en})
    return out

for a in ALL:
    a["photos"] = photos_for(a)

def icon(name, cls="ico"):
    return f'<span class="{cls}" data-ico="{name}" aria-hidden="true"></span>'

IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/></svg>'
WA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 11.5a8 8 0 0 1-11.8 7L4 20l1.5-4.1A8 8 0 1 1 20 11.5z"/><path d="M9 9.5c.3 2 2.5 4.2 4.5 4.5l1-1.2 2 .9c-.2 1-1 1.5-1.8 1.4-3-.4-6-3.3-6.4-6.3C8.2 8 8.8 7.3 9.7 7z"/></svg>'

def wa_link(text=None):
    u = f"https://wa.me/{C['whatsapp']}"
    return u + ("?text=" + quote(text) if text else "")

def mail_link(subject=None, body=None):
    u = f"mailto:{C['email']}"
    q = []
    if subject: q.append("subject=" + quote(subject))
    if body: q.append("body=" + quote(body))
    return u + ("?" + "&".join(q) if q else "")

def clip(s, n=155):
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= n: return s
    cut = s[:n].rsplit(" ", 1)[0].rstrip(",;:.")
    return cut + "…"

def head(lang, title, desc, canon_path, alt_path, og_image="/assets/img/og-image.jpg", robots="index, follow", jsonld=None):
    t = T[lang]
    canon = DOMAIN + canon_path
    alt = DOMAIN + alt_path
    it_url = canon if lang == "it" else alt
    en_url = canon if lang == "en" else alt
    ld = f'\n<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    hre = "" if robots.startswith("noindex") else f'''<link rel="canonical" href="{canon}" />
<link rel="alternate" hreflang="it" href="{it_url}" />
<link rel="alternate" hreflang="en" href="{en_url}" />
<link rel="alternate" hreflang="x-default" href="{it_url}" />
'''
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}" />
<meta name="robots" content="{robots}" />
{hre}<meta name="theme-color" content="#4C0303" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Rome Dream Home" />
<meta property="og:locale" content="{'it_IT' if lang == 'it' else 'en_GB'}" />
<meta property="og:title" content="{E(title)}" />
<meta property="og:description" content="{E(desc)}" />
<meta property="og:url" content="{canon}" />
<meta property="og:image" content="{DOMAIN + og_image}" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" href="/assets/img/favicon-32.png" sizes="32x32" />
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png" />
<link rel="stylesheet" href="/assets/css/style.css" />{ld}
</head>
<body>
"""

def header(lang, current, alt_path):
    t = T[lang]; p = paths(lang)
    def cur(k): return ' aria-current="page"' if k == current else ""
    return f"""<header class="hd bx">
  <div class="wrap hd-in">
    <a class="hd-logo" href="{p['home']}" aria-label="Rome Dream Home"><img src="/assets/img/logo-white.webp" alt="Rome Dream Home" width="915" height="608" /></a>
    <nav class="nav" id="nav" aria-label="{t['nav_label']}">
      <a href="{p['home']}"{cur('home')}>{t['nav_home']}</a>
      <a href="{p['list']}"{cur('list')}>{t['nav_list']}</a>
      <a href="{p['list']}#zone">{t['nav_zones']}</a>
      <a href="{p['home']}#contatti">{t['nav_contact']}</a>
      <a class="btn btn-gold nav-book" href="{p['list']}">{t['book_now']}</a>
    </nav>
    <div class="hd-right">
      <a class="pill lang" href="{alt_path}" hreflang="{other(lang)}" lang="{other(lang)}" aria-label="{t['lang_label']}"><span class="l-cur">{lang.upper()}</span><span class="l-sep">·</span><span class="l-alt">{other(lang).upper()}</span></a>
      <a class="pill" href="{wa_link()}" target="_blank" rel="noopener">{icon('chat')}<span>WhatsApp</span></a>
      <a class="btn btn-gold hd-book" href="{p['list']}">{t['book_now']}</a>
      <button class="burger" aria-label="{t['menu']}" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
"""

def contact_band(lang):
    t = T[lang]
    return f"""<section class="contact bx arcade-t" id="contatti">
  <div class="wrap">
    <span class="orn"></span>
    <h2>{t['contact_h']}</h2>
    <p class="lead">{t['contact_p']}</p>
    <div class="contact-grid">
      <a class="cc" href="{wa_link()}" target="_blank" rel="noopener"><span class="ci"><span class="ico">{WA}</span></span><small>{t['whatsapp']}</small><b>{C['phone']}</b></a>
      <a class="cc" href="tel:{C['phoneTel']}"><span class="ci">{icon('phone')}</span><small>{t['phone']}</small><b>{C['phone']}</b></a>
      <a class="cc" href="tel:{C['supportTel']}"><span class="ci">{icon('phone')}</span><small>{t['support']}</small><b>{C['support']}</b></a>
      <a class="cc cc-mail" href="mailto:{C['email']}"><span class="ci">{icon('mail')}</span><small>{t['email']}</small><b class="em">{C['email']}</b></a>
    </div>
  </div>
</section>
"""

def legal_line():
    L = SITE.get("legal", {})
    bits = []
    if L.get("companyName"): bits.append(E(L["companyName"]))
    if L.get("vatNumber"): bits.append("P. IVA " + E(L["vatNumber"]))
    return f'\n  <p class="f-legal">{" · ".join(bits)}</p>' if bits else ""

def footer(lang):
    t = T[lang]; p = paths(lang)
    return f"""<footer class="footer bx arcade-t">
  <img class="f-logo" src="/assets/img/logo-white.webp" alt="Rome Dream Home" width="915" height="608" loading="lazy" />
  <p class="f-tag">Your home in the Eternal City</p>
  <div class="f-links">
    <a href="tel:{C['phoneTel']}" aria-label="{t['phone']}">{icon('phone')}</a>
    <a href="{wa_link()}" target="_blank" rel="noopener" aria-label="WhatsApp"><span class="ico">{WA}</span></a>
    <a href="mailto:{C['email']}" aria-label="Email">{icon('mail')}</a>
    <a href="{C['instagram']}" target="_blank" rel="noopener" aria-label="Instagram"><span class="ico">{IG}</span></a>
  </div>
  <nav class="f-nav" aria-label="Footer">
    <a href="{p['list']}">{t['nav_list']}</a>
    <a href="{p['list']}?zona=centro">{ZONES[lang]['centro']}</a>
    <a href="{p['list']}?zona=vaticano">{ZONES[lang]['vaticano']}</a>
    <a href="{p['list']}?zona=ponte-milvio">{ZONES[lang]['ponte-milvio']}</a>
    <a href="{p['privacy']}">{t['privacy']}</a>
    <a href="{C['instagram']}" target="_blank" rel="noopener">{C['instagramHandle']}</a>
  </nav>{legal_line()}
  <p class="f-copy">© 2026 Rome Dream Home · Roma</p>
</footer>
"""

def scripts(extra=""):
    return f"""<script src="/assets/js/icons.js"></script>
<script src="/assets/js/site.js"></script>
{extra}
</body>
</html>
"""

def meta_bits(a, lang):
    t = T[lang]; bits = []
    if a.get("guests"): bits.append(("users", f"{a['guests']} {t['guests']}"))
    if a.get("bedrooms"): bits.append(("bed2", f"{a['bedrooms']} " + (t["room"] if a["bedrooms"] == 1 else t["rooms"])))
    if a.get("bathrooms"): bits.append(("sparkles", f"{a['bathrooms']} " + (t["bath"] if a["bathrooms"] == 1 else t["baths"])))
    return bits

def smartness_url(a):
    return ((a.get("booking") or {}).get("smartnessUrl") or "").strip()

def book_href(a, lang):
    """Prenota di un appartamento: calendario Smartness quando configurato, altrimenti richiesta disponibilità (#prenota)."""
    u = smartness_url(a)
    if u:
        return u, ' target="_blank" rel="noopener"'
    return paths(lang)["apt"].format(s=a["slug"]) + "#prenota", ""

def card(a, lang):
    t = T[lang]; p = paths(lang)
    if a.get("placeholder"):
        return f"""<div class="card ph" data-zone="da-confermare">
  <div class="card-img"><img src="/assets/img/logo-white.webp" alt="" loading="lazy" /><span class="card-zone">{E(ZONES[lang]['da-confermare'])}</span></div>
  <div class="card-body"><h3>{t['ph_name']}</h3><p class="card-street">{t['ph_street']}</p></div>
</div>"""
    ph = a["photos"][0]
    src = f"/assets/img/apt/{a['wb']}/{ph['name']}"
    meta = "".join(f"<span>{icon(i)}{E(x)}</span>" for i, x in meta_bits(a, lang))
    st = street_of(a)
    href, extra = book_href(a, lang)
    url = p['apt'].format(s=a['slug'])
    return f"""<div class="card" data-zone="{a['zone']}">
  <a class="card-link" href="{url}" aria-label="{E(a['name'])}"><div class="card-img"><img src="{src}-sm.webp" srcset="{src}-sm.webp 800w, {src}.webp 1400w" sizes="(max-width:760px) 92vw, (max-width:1024px) 46vw, 380px" alt="{E(ph[lang])}" loading="lazy" /><span class="card-zone">{E(ZONES[lang][a['zone']])}</span></div></a>
  <div class="card-body"><h3><a href="{url}">{E(a['name'])}</a></h3><p class="card-street">{icon('pin')}{E(st)}</p>
  <p class="card-meta">{meta}</p>
  <a class="btn btn-b card-book" href="{E(href)}"{extra} data-booking-slot="{a['slug']}" aria-label="{t['book_now']} · {E(a['name'])}">{t['book_now']}</a></div>
</div>"""

def by_slug(s):
    return next(a for a in ALL if a["slug"] == s)

def zone_counts():
    c = {}
    for a in APTS:
        c[a["zone"]] = c.get(a["zone"], 0) + 1
    return c

def n_apts(n, lang):
    t = T[lang]
    return f"{n} {t['apt_one'] if n == 1 else t['apt_many']}"

def filters(lang):
    t = T[lang]; c = zone_counts()
    items = [("tutti", t["all"], len(APTS)), ("centro", ZONES[lang]["centro"], c.get("centro", 0)), ("vaticano", ZONES[lang]["vaticano"], c.get("vaticano", 0)), ("ponte-milvio", ZONES[lang]["ponte-milvio"], c.get("ponte-milvio", 0))]
    if c.get("da-confermare"):
        items.append(("da-confermare", ZONES[lang]["da-confermare"], c["da-confermare"]))
    return f'<div class="filters" role="tablist" aria-label="{t["filter_label"]}">' + "".join(
        f'<button class="f{" on" if k == "tutti" else ""}" data-filter="{k}">{E(l)} <small>{n}</small></button>' for k, l, n in items) + "</div>"

def write(path, content):
    fp = os.path.join(OUT, path.lstrip("/"))
    if path.endswith("/"): fp = os.path.join(fp, "index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(content)

N = len(APTS)

# ---------------- HOME ----------------
def home(lang):
    t = T[lang]; p = paths(lang); q = paths(other(lang))
    slides = [("navona-square", "living-1", "centro", None), ("vatican-luxury", "dining", "vaticano", {"it": "Prati · Vaticano", "en": "Prati · Vatican"}), ("big-bufalo", "living-billiard", "centro", None)]
    sl = ""
    for i, (s, ph, z, lab) in enumerate(slides):
        a = by_slug(s)
        zl = lab[lang] if lab else ZONES[lang][z]
        src = f"/assets/img/apt/{a['wb']}/{ph}"
        alt = next((x[lang] for x in a["photos"] if x["name"] == ph), a["name"])
        sl += f'<div class="slide{" on" if i == 0 else ""}" data-name="{E(a["name"])}" data-zone="{E(zl)}"><img src="{src}.webp" alt="{E(a["name"])} – {E(alt)}" {"fetchpriority=\"high\"" if i == 0 else ""} /></div>'
    feat_order = ["navona-square", "big-bufalo", "vatican-luxury", "babuino", "new-vatican", "spanish-square"]
    feat = "".join(card(by_slug(s), lang) for s in feat_order if by_slug(s) in APTS)
    c = zone_counts()
    def zimg(s):
        a = by_slug(s); pp = a["photos"][0]; return f"/assets/img/apt/{a['wb']}/{pp['name']}-sm.webp"
    ld = {"@context": "https://schema.org", "@type": "LodgingBusiness", "name": "Rome Dream Home", "url": DOMAIN + p["home"],
          "logo": DOMAIN + "/assets/img/logo-bordeaux.webp", "image": DOMAIN + "/assets/img/og-image.jpg",
          "telephone": C["phoneTel"], "email": C["email"], "sameAs": [C["instagram"]],
          "address": {"@type": "PostalAddress", "addressLocality": "Roma", "addressCountry": "IT"}}
    h = head(lang, t["t_home"], t["d_home"].format(n=N), p["home"], q["home"], jsonld=ld)
    h += header(lang, "home", q["home"])
    first = by_slug(slides[0][0])
    h += f"""<section class="hero" aria-label="{'Copertina' if lang == 'it' else 'Cover'}">
  <div class="hero-brand bx arcade-b">
    <img class="hero-logo" src="/assets/img/logo-white.webp" alt="Rome Dream Home" width="915" height="608" />
    <h1 class="eyebrow">{t['hero_eyebrow']}</h1>
    <p class="hero-line">{t['hero_line']}</p>
    <p class="hero-sub">{t['hero_sub'].format(N=word(N, lang, True))}</p>
    <div class="hero-cta">
      <a class="btn btn-gold" href="{p['list']}">{t['cta_discover']}</a>
      <a class="btn btn-line" href="#contatti">{t['cta_contact']}</a>
    </div>
  </div>
  <div class="hero-slides" id="heroSlides">
    {sl}
    <button class="sl-nav sl-prev" aria-label="{t['prev_photo']}">{icon('chevL')}</button>
    <button class="sl-nav sl-next" aria-label="{t['next_photo']}">{icon('chevR')}</button>
    <div class="sl-cap"><b id="slName">{E(first['name'])}</b><span id="slZone">{E(ZONES[lang]['centro'])}</span></div>
    <div class="sl-dots" id="slDots"></div>
  </div>
</section>

<section class="sec">
  <div class="wrap intro">
    <div>
      <p class="kicker">Rome Dream Home</p>
      <h2>{t['intro_h']}</h2>
      <p>{t['intro_p']}</p>
      <div class="stats">
        <div class="stat"><b>{N}</b><span>{t['stat_apts']}</span></div>
        <div class="stat"><b>3</b><span>{t['stat_zones']}</span></div>
        <div class="stat"><b>2020</b><span>{t['stat_since']}</span></div>
      </div>
    </div>
    <div class="intro-photo"><img src="/assets/img/apt/giuliana/living-2.webp" alt="{t['intro_alt']}" loading="lazy" /></div>
  </div>
</section>

<section class="sec" id="zone" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head"><span class="orn"></span><h2 class="sec-title">{t['zones_h']}</h2><p class="sec-sub">{t['zones_sub']}</p></div>
    <div class="zones">
      <a class="zone" href="{p['list']}?zona=centro"><div class="zone-arch"><img src="{zimg('crystal-trevi')}" alt="{E(ZONES[lang]['centro'])}" loading="lazy" /></div><h3>{E(ZONES[lang]['centro'])}</h3><p>{n_apts(c.get('centro',0), lang)}</p></a>
      <a class="zone" href="{p['list']}?zona=vaticano"><div class="zone-arch"><img src="{zimg('catone')}" alt="{E(ZONES[lang]['vaticano'])}" loading="lazy" /></div><h3>{E(ZONES[lang]['vaticano'])}</h3><p>{n_apts(c.get('vaticano',0), lang)}</p></a>
      <a class="zone" href="{p['list']}?zona=ponte-milvio"><div class="zone-arch"><img src="{zimg('ponte-milvio')}" alt="Ponte Milvio" loading="lazy" /></div><h3>Ponte Milvio</h3><p>{n_apts(c.get('ponte-milvio',0), lang)}</p></a>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:10px">
  <div class="wrap">
    <div class="sec-head"><span class="orn"></span><h2 class="sec-title">{t['feat_h']}</h2><p class="sec-sub">{t['feat_sub']}</p></div>
    <div class="grid">{feat}</div>
    <div class="more"><a class="btn btn-b" href="{p['list']}">{t['feat_all'].format(n=N)}</a></div>
  </div>
</section>
"""
    h += contact_band(lang) + footer(lang) + scripts()
    write(p["home"], h)

# ---------------- LISTING ----------------
def listing(lang):
    t = T[lang]; p = paths(lang); q = paths(other(lang))
    cards = "".join(card(a, lang) for a in APTS)
    h = head(lang, t["t_list"], t["d_list"].format(n=N), p["list"], q["list"])
    h += header(lang, "list", q["list"])
    h += f"""<section class="phero bx arcade-b">
  <p class="eyebrow">Rome Dream Home</p>
  <h1>{t['list_h']}</h1>
  <p>{t['list_sub'].format(N=word(N, lang, True))}</p>
</section>
<section class="sec" id="zone">
  <div class="wrap">
""" + filters(lang) + f"""
    <div class="grid" id="aptGrid">{cards}</div>
    <p class="sec-lead" id="emptyMsg" hidden style="text-align:center;margin-top:30px">{t['empty']}</p>
  </div>
</section>
"""
    h += contact_band(lang) + footer(lang) + scripts()
    write(p["list"], h)

# ---------------- APARTMENT PAGES ----------------
AMEN_ICON = [
    ("wi-fi", "wifi"), ("wifi", "wifi"), ("tv", "tv"), ("televis", "tv"), ("aria condizionata", "snow"), ("air conditioning", "snow"),
    ("riscaldamento", "sun"), ("heating", "sun"), ("lavatrice", "washer"), ("washing", "washer"), ("lavastoviglie", "dishwasher"), ("dishwasher", "dishwasher"),
    ("caff", "coffee"), ("coffee", "coffee"), ("espresso", "coffee"), ("nespresso", "coffee"),
    ("letto", "bed2"), ("letti", "bed2"), ("bed", "bed2"), ("divano", "sofa"), ("sofa", "sofa"), ("camera", "bed2"), ("bedroom", "bed2"),
    ("bagn", "sparkles"), ("bathroom", "sparkles"), ("ascensore", "elevator"), ("elevator", "elevator"),
    ("biliardo", "star"), ("billiard", "star"), ("ping", "star"), ("terrazz", "sun"), ("terrace", "sun"), ("cucina", "oven"), ("kitchen", "oven"),
    ("forno", "oven"), ("oven", "oven"), ("piano", "oven"), ("hob", "oven"), ("tavolo da pranzo", "dining"), ("dining", "dining"),
    ("culla", "baby"), ("baby", "baby"), ("cot", "baby"), ("lavoro", "clipboard"), ("workspace", "clipboard"), ("animali", "heart"), ("pet", "heart"),
    ("vista", "camera"), ("view", "camera"), ("pianoforte", "music"), ("piano in", "music"), ("soppalco", "house"), ("loft", "house"),
    ("biancheria", "bed1"), ("linen", "bed1"), ("frigorifero", "fridge"), ("fridge", "fridge"),
]
def amen_icon(ti, te=""):
    tl = (ti + " " + te).lower()
    for k, v in AMEN_ICON:
        if k in tl: return v
    return "check"

def booking_block(a, lang):
    t = T[lang]
    sp = SITE.get("smartpms", {})
    if sp.get("enabled"):
        pid = (sp.get("propertyIds") or {}).get(a["slug"], "")
        inner = sp.get("widgetHtml") or ""
        if not inner and sp.get("bookingEngineUrl"):
            url = sp["bookingEngineUrl"].rstrip("/") + (f"?property_id={quote(str(pid))}" if pid else "")
            inner = f'<a class="btn btn-gold" href="{E(url)}" target="_blank" rel="noopener">{"Prenota online" if lang == "it" else "Book online"}</a>'
        return f'<div class="slot smartpms" data-smartpms-slot="{a["slug"]}" data-smartpms-id="{E(str(pid))}">{inner}</div>'
    wa = wa_link(t["wa_apt"].format(name=a["name"]))
    ml = mail_link(t["mail_subject"].format(name=a["name"]), t["mail_body"].format(name=a["name"]))
    return f"""<!-- SMARTPMS INTEGRATION SLOT ({a['slug']}): disattivato. Per attivarlo: data/site.json → smartpms.enabled = true -->
      <div class="avail">
        <p class="avail-h">{t['avail_h']}</p>
        <p class="avail-p">{t['avail_p']}</p>
        <a class="btn btn-gold" href="{E(wa)}" target="_blank" rel="noopener"><span class="ico">{WA}</span>{t['avail_wa']}</a>
        <a class="btn btn-line avail-mail" href="{E(ml)}">{icon('mail')}{t['avail_mail']}</a>
      </div>"""

def apartment(a, lang):
    if a.get("placeholder"):
        return
    t = T[lang]; p = paths(lang); q = paths(other(lang))
    ph = a["photos"]
    def src(x, sm=False): return f"/assets/img/apt/{a['wb']}/{x['name']}{'-sm' if sm else ''}.webp"
    gal = ""
    for i, x in enumerate(ph[:5]):
        gal += f'<button class="g{i}" data-lb="{i}" aria-label="{t["open_photo"].format(i=i+1)}"><img src="{src(x, i > 0)}" alt="{E(x[lang])}" {"fetchpriority=\"high\"" if i == 0 else "loading=\"lazy\""} />' + (f'<span class="all">{t["photos_all"].format(n=len(ph))}</span>' if i == min(4, len(ph) - 1) and len(ph) > 1 else "") + "</button>"
    strip = "".join(f'<button data-lb="{i}" aria-label="{t["open_photo"].format(i=i+1)}"><img src="{src(x, True)}" alt="{E(x[lang])}" loading="lazy" /></button>' for i, x in enumerate(ph[5:], start=5))
    facts = []
    if a.get("guests"): facts.append(("users", a["guests"], t["guests_l"]))
    if a.get("bedrooms"): facts.append(("bed2", a["bedrooms"], t["Rooms"] if a["bedrooms"] > 1 else t["Room"]))
    if a.get("bathrooms"): facts.append(("sparkles", a["bathrooms"], t["Baths"] if a["bathrooms"] > 1 else t["Bath"]))
    if a.get("sqm"): facts.append(("house", a["sqm"], "m²"))
    elif a.get("beds"): facts.append(("bed1", a["beds"], t["beds"]))
    fh = "".join(f'<div class="fact">{icon(i)}<b>{v}</b><span>{l}</span></div>' for i, v, l in facts)
    am_it = a.get("amenities", []); am_l = amen_of(a, lang)
    am = "".join(f'<div class="am">{icon(amen_icon(am_it[i] if i < len(am_it) else x, x))}<span>{E(x)}</span></div>' for i, x in enumerate(am_l))
    lbdata = json.dumps([{"src": src(x), "alt": x[lang]} for x in ph], ensure_ascii=False)
    zone = ZONES[lang][a["zone"]]
    st = street_of(a)
    addr = f"{st}, {t['rome']}" if st and st != "Trastevere" else f"Trastevere, {t['rome']}"
    cin = a.get("cin")
    cin_html = f'\n    <p class="cin"><span>{t["cin"]}</span> {E(cin)}</p>' if cin else ""
    desc = desc_of(a, lang)
    canon = p["apt"].format(s=a["slug"]); alt = q["apt"].format(s=a["slug"])
    og = f"/assets/img/apt/{a['wb']}/{ph[0]['name']}.webp"
    ld = {"@context": "https://schema.org", "@type": "Apartment", "name": a["name"], "description": desc, "url": DOMAIN + canon,
          "image": [DOMAIN + src(x) for x in ph[:5]],
          "address": {"@type": "PostalAddress", "streetAddress": st, "addressLocality": "Roma", "addressCountry": "IT"}}
    if a.get("guests"): ld["occupancy"] = {"@type": "QuantitativeValue", "maxValue": a["guests"]}
    if a.get("bedrooms"): ld["numberOfBedrooms"] = a["bedrooms"]
    if a.get("bathrooms"): ld["numberOfBathroomsTotal"] = a["bathrooms"]
    if cin: ld["identifier"] = cin
    h = head(lang, t["t_apt"].format(name=a["name"], zone=zone), clip(t["d_apt"].format(name=a["name"], zone=zone, desc=desc), 158), canon, alt, jsonld=ld)
    h += header(lang, "list", alt)
    zone_lbl = f"{t['zone_of']} {E(zone)}" if t["zone_of"] else E(zone)
    h += f"""<div class="wrap apt-top">
  <nav class="crumbs" aria-label="{t['crumbs']}"><a href="{p['home']}">Home</a><span>›</span><a href="{p['list']}">{t['nav_list']}</a><span>›</span><a href="{p['list']}?zona={a['zone']}">{E(zone)}</a><span>›</span><span>{E(a['name'])}</span></nav>
  <div class="apt-title">
    <div>
      <p class="kicker">{E(zone)}</p>
      <h1>{E(a['name'])}</h1>
      <p class="apt-addr">{icon('pin')}{E(addr)}</p>
    </div>
    <a class="btn btn-gold apt-book" href="{E(book_href(a, lang)[0])}"{book_href(a, lang)[1]} data-booking-slot="{a['slug']}">{t['book_now']}</a>
  </div>
  <div class="gal">{gal}</div>
  {f'<div class="gal-strip">{strip}</div>' if strip else ''}
</div>

<div class="wrap apt-body">
  <div>
    <div class="facts" style="grid-template-columns:repeat({max(1,len(facts))},1fr)">{fh}</div>
    <h2 class="h-sec">{t['the_apt']}</h2>
    <p class="apt-desc">{E(desc)}</p>
    <h2 class="h-sec">{t['services']}</h2>
    <div class="amen">{am}</div>
    <div class="loc">
      <h2 class="h-sec">{t['location']}</h2>
      <div class="loc-card">{icon('pin')}<div><b>{E(st)}</b><span>{t['rome']} · {zone_lbl}</span></div></div>
    </div>{cin_html}
  </div>
  <aside class="book bx" id="prenota">
    <div class="book-in">
      <p class="eyebrow">{t['book']}</p>
      <h2>{E(a['name'])}</h2>
      {booking_block(a, lang)}
      <div class="book-contacts">
        <a href="tel:{C['phoneTel']}">{icon('phone')}<span><small>{t['phone_wa']}</small>{C['phone']}</span></a>
        <a href="tel:{C['supportTel']}">{icon('phone')}<span><small>{t['support']}</small>{C['support']}</span></a>
        <a href="mailto:{C['email']}">{icon('mail')}<span><small>{t['email']}</small>{C['email']}</span></a>
      </div>
    </div>
  </aside>
</div>
<div style="height:60px"></div>
"""
    others = [x for x in APTS if x["zone"] == a["zone"] and x["slug"] != a["slug"] and not x.get("placeholder")][:3]
    if others:
        h += f"""<section class="sec" style="padding-top:30px"><div class="wrap">
  <div class="sec-head"><span class="orn"></span><h2 class="sec-title">{t['same_zone']}</h2><p class="sec-sub">{E(zone)}</p></div>
  <div class="grid">{"".join(card(x, lang) for x in others)}</div>
</div></section>
"""
    h += contact_band(lang) + footer(lang)
    h += f"""<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="{t['photo']}"><button class="x" aria-label="{t['close']}">{icon('x')}</button><button class="p" aria-label="{t['prev']}">{icon('chevL')}</button><img alt="" /><button class="n" aria-label="{t['next']}">{icon('chevR')}</button></div>
<script>window.RDH_PHOTOS = {lbdata};</script>
"""
    h += scripts()
    write(canon, h)

# ---------------- PRIVACY ----------------
def privacy(lang):
    t = T[lang]; p = paths(lang); q = paths(other(lang))
    L = SITE.get("legal", {})
    owner = E(L["companyName"]) if L.get("companyName") else "Rome Dream Home"
    vat = f" (P. IVA {E(L['vatNumber'])})" if L.get("vatNumber") else ""
    if lang == "it":
        body = f"""
  <p class="upd">Ultimo aggiornamento: dicembre 2026</p>
  <h2>Titolare del trattamento</h2>
  <p>Il titolare del trattamento è {owner}{vat}, contattabile all’indirizzo <a href="mailto:{C['email']}">{C['email']}</a> o al numero <a href="tel:{C['phoneTel']}">{C['phone']}</a>.</p>
  <h2>Dati trattati</h2>
  <p>Questo sito è un sito vetrina: non ha moduli di contatto, aree riservate né sistemi di registrazione. Se ci scrivete via email o WhatsApp, oppure ci chiamate, trattiamo i dati che ci comunicate (per esempio nome, recapito, date del soggiorno e numero di ospiti) solo per rispondere alla vostra richiesta e gestire l’eventuale prenotazione.</p>
  <p>Come ogni sito web, il servizio di hosting che ospita le pagine registra dati tecnici di accesso (per esempio indirizzo IP, data e ora, pagina richiesta, tipo di browser) per garantire sicurezza e funzionamento del sito.</p>
  <h2>Cookie e servizi esterni</h2>
  <p>Questo sito non usa cookie di profilazione, strumenti di statistica o di tracciamento e non incorpora contenuti di terze parti. I caratteri tipografici sono ospitati direttamente sul sito. Per questo non viene mostrato alcun banner per i cookie.</p>
  <p>I link a WhatsApp e Instagram portano a servizi esterni, regolati dalle rispettive informative privacy, solo quando li aprite.</p>
  <h2>Base giuridica e conservazione</h2>
  <p>I dati sono trattati per rispondere alle richieste e per dare esecuzione a misure precontrattuali o contrattuali (art. 6, par. 1, lett. b del Regolamento UE 2016/679) e sono conservati per il tempo necessario a tali finalità e agli obblighi di legge.</p>
  <h2>I vostri diritti</h2>
  <p>Potete chiedere accesso, rettifica, cancellazione, limitazione o opposizione al trattamento dei vostri dati, e la portabilità, scrivendo a <a href="mailto:{C['email']}">{C['email']}</a>. Avete inoltre il diritto di proporre reclamo al Garante per la protezione dei dati personali.</p>
"""
    else:
        vat = f" (VAT no. {E(L['vatNumber'])})" if L.get("vatNumber") else ""
        body = f"""
  <p class="upd">Last updated: December 2026</p>
  <h2>Data controller</h2>
  <p>The data controller is {owner}{vat}, which can be contacted at <a href="mailto:{C['email']}">{C['email']}</a> or on <a href="tel:{C['phoneTel']}">{C['phone']}</a>.</p>
  <h2>Data we process</h2>
  <p>This is a showcase website: it has no contact forms, members’ areas or registration systems. If you write to us by email or WhatsApp, or call us, we process the details you share (for example your name, contact details, dates of stay and number of guests) only to answer your request and manage any booking.</p>
  <p>As with any website, the hosting service that serves the pages records technical access data (for example IP address, date and time, requested page, browser type) to keep the site secure and working.</p>
  <h2>Cookies and external services</h2>
  <p>This website does not use profiling cookies, analytics or tracking tools, and does not embed third-party content. Fonts are hosted directly on the site. For this reason, no cookie banner is shown.</p>
  <p>Links to WhatsApp and Instagram lead to external services, governed by their own privacy notices, only when you open them.</p>
  <h2>Legal basis and retention</h2>
  <p>Data is processed to answer requests and to take steps prior to or to perform a contract (Art. 6(1)(b) of Regulation (EU) 2016/679) and is kept for as long as needed for these purposes and for legal obligations.</p>
  <h2>Your rights</h2>
  <p>You may request access, rectification, erasure, restriction or objection to the processing of your data, and data portability, by writing to <a href="mailto:{C['email']}">{C['email']}</a>. You also have the right to lodge a complaint with the Italian Data Protection Authority (Garante per la protezione dei dati personali).</p>
"""
    h = head(lang, t["t_priv"], t["d_priv"], p["privacy"], q["privacy"])
    h += header(lang, "", q["privacy"])
    h += f"""<section class="phero bx arcade-b">
  <p class="eyebrow">Rome Dream Home</p>
  <h1>{t['privacy']}</h1>
</section>
<section class="sec"><div class="wrap legal-text">{body}</div></section>
"""
    h += footer(lang) + scripts()
    write(p["privacy"], h)

# ---------------- 404 ----------------
def notfound():
    lang = "it"; t = T[lang]; p = paths(lang); te = T["en"]; pe = paths("en")
    h = head(lang, t["t_404"], t["d_404"], "/404.html", "/404.html", robots="noindex, follow")
    h += header(lang, "", "/en/")
    h += f"""<section class="phero bx arcade-b">
  <p class="eyebrow">Errore 404 · Error 404</p>
  <h1>{t['nf_h']}</h1>
  <p>{t['nf_p']}</p>
  <p lang="en" class="nf-en">{te['nf_p']}</p>
  <div class="hero-cta nf-cta">
    <a class="btn btn-gold" href="/">{t['nf_home']}</a>
    <a class="btn btn-line" href="/appartamenti/">{t['nf_list']}</a>
    <a class="btn btn-line" href="/en/" lang="en">English version</a>
  </div>
</section>
"""
    h += footer(lang) + scripts()
    write("/404.html", h)

# ---------------- SEO files, redirects ----------------
OLD_SLUGS = {  # slug del sito attuale (www.romedreamhome.it) -> slug nuovo
    "babuino": "babuino", "new-vatican": "new-vatican", "spanish-square": "spanish-square", "campo-marzio": "campo-marzio",
    "trevi-fountain": "trevi-fountain", "navona-square": "navona-square", "crystal-trevi": "crystal-trevi",
    "via-del-tritone": "bufalino", "via-della-frezza": "via-della-frezza", "ponte-milvio": "ponte-milvio",
    "trastevere": "trastevere", "vatican-luxury": "vatican-luxury",
    "porta-romana": None, "imbonati": None,  # appartamenti di Milano del vecchio sito: verso l’elenco
}
WP_OLD = {"directory/babuino169": "babuino", "directory/bufalo": "spanish-square", "directory/new-vatican-big-apartment": "new-vatican"}

def redirects():
    vis = {a["slug"] for a in APTS}
    R = []  # (source, destination)
    def add(s, d):
        if (s, d) not in R and s != d: R.append((s, d))
    for old, new in OLD_SLUGS.items():
        dest = f"/appartamenti/{new}/" if new and new in vis else "/appartamenti/"
        for v in (f"/appartamenti/{old}", f"/appartamenti/{old}/", f"/appartamenti/{old}/index.html", f"/appartamenti/{old}.html"):
            add(v, dest)
        # prototipo precedente in inglese
        for v in (f"/en/apartments/{old}", f"/en/apartments/{old}/", f"/en/apartments/{old}/index.html"):
            add(v, f"/en/apartments/{new}/" if new and new in vis else "/en/apartments/")
    for a in APTS:
        if a.get("placeholder"): continue
        s = a["slug"]
        add(f"/appartamenti/{s}", f"/appartamenti/{s}/")
        add(f"/appartamenti/{s}.html", f"/appartamenti/{s}/")
        add(f"/en/apartments/{s}", f"/en/apartments/{s}/")
    for s, d in [("/appartamenti", "/appartamenti/"), ("/appartamenti.html", "/appartamenti/"), ("/appartamenti/index.html", "/appartamenti/"),
                 ("/index.html", "/"), ("/en", "/en/"), ("/en/index.html", "/en/"),
                 ("/en/apartments", "/en/apartments/"), ("/en/apartments/index.html", "/en/apartments/"),
                 ("/privacy", "/privacy/"), ("/privacy/index.html", "/privacy/"), ("/en/privacy", "/en/privacy/"),
                 ("/contatti", "/#contatti"), ("/contatti/", "/#contatti"), ("/en/contact", "/en/#contatti"), ("/en/contact/", "/en/#contatti"),
                 ("/chi-siamo", "/"), ("/chi-siamo/", "/"), ("/servizi", "/"), ("/servizi/", "/"),
                 ("/en/about", "/en/"), ("/en/about/", "/en/"), ("/en/services", "/en/"), ("/en/services/", "/en/"),
                 ("/home", "/"), ("/list", "/appartamenti/")]:
        add(s, d)
    for s, new in WP_OLD.items():
        add("/" + s, f"/appartamenti/{new}/"); add("/" + s + "/", f"/appartamenti/{new}/")
    return R

def seo_files():
    urls = []
    def pair(it, en, pr):
        urls.append((it, en, pr)); urls.append((en, it, pr))
    pair("/", "/en/", "1.0")
    pair("/appartamenti/", "/en/apartments/", "0.9")
    for a in APTS:
        if a.get("placeholder"): continue
        pair(f"/appartamenti/{a['slug']}/", f"/en/apartments/{a['slug']}/", "0.8")
    pair("/privacy/", "/en/privacy/", "0.3")
    x = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for i in range(0, len(urls), 2):
        it, en, pr = urls[i]
        for u in (it, en):
            x.append(f"  <url>\n    <loc>{DOMAIN}{u}</loc>\n    <xhtml:link rel=\"alternate\" hreflang=\"it\" href=\"{DOMAIN}{it}\" />\n    <xhtml:link rel=\"alternate\" hreflang=\"en\" href=\"{DOMAIN}{en}\" />\n    <xhtml:link rel=\"alternate\" hreflang=\"x-default\" href=\"{DOMAIN}{it}\" />\n    <priority>{pr}</priority>\n  </url>")
    x.append("</urlset>\n")
    open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(x))
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    R = redirects()
    vj = {"trailingSlash": True, "redirects": [{"source": s, "destination": d, "permanent": True} for s, d in R]}
    open(os.path.join(OUT, "vercel.json"), "w").write(json.dumps(vj, indent=2, ensure_ascii=False) + "\n")
    lines = ["# Redirect dal sito precedente (Netlify / Cloudflare Pages)"]
    for s, d in R:
        if "#" in d:
            # _redirects non gestisce i frammenti in modo affidabile su tutti gli host: si usa la pagina senza frammento
            d2 = d.split("#")[0] or "/"
            lines.append(f"{s}  {d2}  301")
        else:
            lines.append(f"{s}  {d}  301")
    lines.append("")
    lines.append("# Pagina 404")
    lines.append("/*  /404.html  404")
    open(os.path.join(OUT, "_redirects"), "w").write("\n".join(lines) + "\n")
    return len(R), len(urls)

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(os.path.join(SRC, "assets"), os.path.join(OUT, "assets"))
    for lang in ("it", "en"):
        home(lang); listing(lang); privacy(lang)
        for a in APTS: apartment(a, lang)
    notfound()
    nr, nu = seo_files()
    print(f"built: {N} visible apartments, {nr} redirects, {nu} sitemap urls")


# ---------------- Anteprima GitHub Pages (solo se richiesto) ----------------
# Uso: RDH_BASE_PATH=/rome-dream-home RDH_PREVIEW=1 python build_launch.py
# Senza queste variabili l'output per www.romedreamhome.it resta invariato.
def apply_preview():
    base = os.environ.get("RDH_BASE_PATH", "").strip().rstrip("/")
    preview = os.environ.get("RDH_PREVIEW", "") == "1"
    if base and not base.startswith("/"):
        base = "/" + base
    if not base and not preview:
        return
    n = 0
    for dp, _, files in os.walk(OUT):
        for f in files:
            if not f.endswith((".html", ".css", ".js", ".xml", ".txt", ".json")) and f != "_redirects":
                continue
            fp = os.path.join(dp, f)
            t = open(fp, encoding="utf-8").read()
            o = t
            if base:
                # percorsi assoluti interni: href="/...", src="/...", srcset, JSON delle foto
                t = re.sub(r'((?:href|src|action)=\")/(?!/)', lambda m: m.group(1) + base + "/", t)
                t = re.sub(r'(srcset=\")([^\"]*)', lambda m: m.group(1) + re.sub(r'(^|,\s*)/(?!/)', lambda k: k.group(1) + base + "/", m.group(2)), t)
                t = re.sub(r'(\bsrc\":\s*\")/(?!/)', lambda m: m.group(1) + base + "/", t)
                t = re.sub(r'(url\([\'"]?)/(?!/)', lambda m: m.group(1) + base + "/", t)
            if preview and f.endswith(".html"):
                t = re.sub(r'<meta name="robots" content="[^"]*" />', '<meta name="robots" content="noindex, nofollow" />', t)
            if t != o:
                open(fp, "w", encoding="utf-8").write(t); n += 1
    if preview:
        open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nDisallow: /\n")
        open(os.path.join(OUT, ".nojekyll"), "w").write("")
    print(f"preview: base={base or '/'} noindex={preview} files changed={n}")

if __name__ == "__main__":
    build()
    apply_preview()
