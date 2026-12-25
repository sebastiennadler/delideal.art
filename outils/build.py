import re
#!/usr/bin/env python3
"""Générateur des pages de delideal.art.

Un seul gabarit (head, navbar, footer) pour toutes les pages.
On ne touche jamais la navbar dans les HTML :
on modifie ce fichier (pages fixes) ou outils/recueil.json (les poèmes),
puis on lance :  python3 outils/build.py

Les textes des poèmes vivent dans outils/recueil.json, reproduits à
l'identique depuis le manuscrit de l'auteur ; chaque poème porte la date de
sa première publication sur poeme-france.com et le lien vers sa page.
"""
import html
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = "20261225a"          # à changer à chaque modification de css/ ou js/
SITE = "https://delideal.art"
NAV = [("index.html", "Accueil"), ("poemes.html", "Poèmes"), ("le-livre.html", "Le livre"),
       ("musique.html", "Musique"), ("soutenir.html", "Soutenir"), ("contact.html", "Contact")]
# ("a-propos.html", "À propos") : page retirée du menu le 29/10/2026 à la demande de l'auteur, à réécrire par lui.
PF_AUTEUR = "https://www.poeme-france.com/auteur/delideal/"
TIPEEE = "https://fr.tipeee.com/delideal"
INSTAGRAM = "https://www.instagram.com/delideal.art/"
FACEBOOK = "https://www.facebook.com/sebichouEstDelideal"   # si le nom d'utilisateur de la page change, c'est la seule ligne à modifier
AMAZON = "https://www.amazon.fr/dp/B0HPXCFGB5"   # fiche Amazon de l’EPUB (ASIN B0HPXCFGB5, 9,70 €) ; v5 republiée le 10/12/2026 ; mettre "" pour afficher « à paraître »
PRIX = "9,70 €"
LIVRE_NUM = (f'Le recueil existe aussi en livre numérique, <a href="{AMAZON}" rel="noopener">sur Amazon</a>.' if AMAZON
             else 'Le recueil paraîtra bientôt en livre numérique, sur Amazon.')
LIVRE_NUM_LISEUSE = (f'Le recueil existe aussi en livre numérique, <a href="{AMAZON}" rel="noopener">sur Amazon</a>, pour ceux qui préfèrent le lire sur une liseuse.' if AMAZON
                     else 'Le recueil paraîtra bientôt en livre numérique, sur Amazon, pour ceux qui préfèrent le lire sur une liseuse.')
AVIS_AMAZON = (f'Laissez un avis <a href="{AMAZON}" rel="noopener">sur Amazon</a>, même en trois lignes : c’est ce qui rend un livre visible.' if AMAZON
               else 'Quand le livre sera sur Amazon, laissez-y un avis, même en trois lignes : c’est ce qui rend un livre visible.')
ARCHIVE = "https://web.archive.org/web/20250914075727/https://www.poeme-france.com/auteur/delideal/"

HEAD = """<!DOCTYPE html>
<html data-theme="light" lang="fr">
<head>
<meta charset="utf-8">
<script>(function(){{try{{var t=localStorage.getItem("delideal-theme");if(t==="dark"||t==="light"){{document.documentElement.setAttribute("data-theme",t);}}}}catch(e){{}}}})();</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="robots" content="{robots}">
<meta name="author" content="Delideal">
<meta name="theme-color" content="#fbf7ef" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#151516" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{canonical}">
<meta property="og:site_name" content="Delideal — poèmes">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="{ogtype}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="fr_FR">
<meta property="og:image" content="https://delideal.art/partage/carte-2026-10-28.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Marcher sur un fil — Fragments de sensibilité bipolaire — Delideal, poèmes">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://delideal.art/partage/carte-2026-10-28.png">
<link rel="icon" href="{rel}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{rel}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{rel}apple-touch-icon.png">
<link rel="preload" href="{rel}fonts/eb-garamond-latin-400-normal.woff" as="font" type="font/woff" crossorigin>
{head_extra}<link rel="stylesheet" href="{rel}css/style.css?v={v}">
<script defer src="{rel}js/site.js?v={v}"></script>
<script data-goatcounter="https://delideal.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</head>
<body>
<a class="skip-link" href="#main">Aller au contenu</a>
<!-- ===== Barre de navigation commune (générée par outils/build.py : ne pas modifier à la main) ===== -->
<nav class="navbar">
<div class="navbar-container">
<span class="site-brand">Delideal <small>poèmes</small></span>
<ul class="nav-links" id="primary-nav">
{nav}
</ul>
<div class="nav-actions">
<button aria-label="Changer le thème" class="theme-toggle" id="theme-toggle" type="button"><span class="theme-icon">☀︎</span></button>
<button aria-controls="primary-nav" aria-expanded="false" aria-label="Ouvrir le menu" class="hamburger" id="menu-toggle" type="button">☰</button>
</div>
</div>
</nav>
<main id="main">
"""

FOOT = """</main>
<footer>
<p>© {year} Delideal. Textes écrits depuis 2000, publiés depuis 2014. Textes, chansons et enregistrements : tous droits réservés.</p>
<p><a href="{rel}contact.html">Contact</a> · <a href="{rel}credits.html">Crédits</a> · <a href="{rel}soutenir.html">Soutenir</a> · <a href="{TIPEEE}" rel="noopener">Tipeee</a> · <a href="{rel}mentions-legales.html">Mentions légales</a></p>
<p><a href="{INSTAGRAM}" rel="noopener">Instagram</a> · <a href="{FACEBOOK}" rel="noopener">Facebook</a> · <a href="{CHAINE_YT}" rel="noopener">YouTube</a></p>
</footer>
</body>
</html>
"""

def esc(s):
    return html.escape(s, quote=False)

def nav_html(rel):
    return "\n".join(f'<li><a href="{rel}{href}">{label}</a></li>' for href, label in NAV)

def jsonld_livre():
    """Données structurées (schema.org/Book) pour les moteurs de recherche ; l'offre Amazon s'ajoute dès que le lien existe."""
    import json as _json
    d = {"@context": "https://schema.org", "@type": "Book", "name": FRONT["title"], "alternateName": f'{FRONT["title"]} — {FRONT["subtitle"]}',
         "author": {"@type": "Person", "name": "Delideal", "url": SITE + "/"}, "inLanguage": "fr", "genre": "Poésie",
         "bookFormat": "https://schema.org/EBook", "url": SITE + "/le-livre.html", "image": SITE + "/partage/carte-2026-10-28.png",
         "contributor": {"@type": "Person", "name": "Isabelle Jespersen"},
         "isAccessibleForFree": True, "numberOfPages": pages_pdf("livre/marcher-sur-un-fil.pdf")}
    if AMAZON:
        d["offers"] = {"@type": "Offer", "url": AMAZON, "price": "9.70", "priceCurrency": "EUR", "availability": "https://schema.org/InStock"}
    return '<script type="application/ld+json">' + _json.dumps(d, ensure_ascii=False) + '</script>\n'

def _ld(d):
    import json as _json
    return '<script type="application/ld+json">' + _json.dumps(d, ensure_ascii=False) + '</script>\n'

AUTEUR_LD = {"@type": "Person", "name": "Delideal", "url": SITE + "/"}

def jsonld_auteur():
    """Qui est Delideal et où le trouver : aide les moteurs à relier le site, les chaînes et les pages de l'auteur."""
    return _ld({"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": "Delideal", "alternateName": "Delideal, poèmes et chansons", "url": SITE + "/", "inLanguage": "fr"},
        {"@type": "Person", "name": "Delideal", "url": SITE + "/", "jobTitle": "Poète, parolier", "description": "Auteur du recueil de poèmes Marcher sur un fil, fragments de sensibilité bipolaire, et des chansons qui en sont tirées.",
         "sameAs": ["https://www.youtube.com/@delideal", CHAINE_YT, INSTAGRAM, FACEBOOK, TIPEEE, PF_AUTEUR]}]})

def _duree_iso(d):
    import re as _re
    m = _re.match(r"(\d+) min (\d+)", d or "")
    return f"PT{int(m.group(1))}M{int(m.group(2))}S" if m else None

def jsonld_chansons():
    items = []
    for i, mq in enumerate(MAQUETTES, 1):
        rec = {"@type": "MusicRecording", "name": mq["title"], "byArtist": {"@type": "MusicGroup", "name": "Delideal", "url": SITE + "/"},
               "inLanguage": "fr", "url": f'{SITE}/musique.html#chanson-{mq["slug"]}', "isAccessibleForFree": True,
               "recordingOf": {"@type": "MusicComposition", "name": mq["title"], "lyricist": AUTEUR_LD}}
        if mq.get("genre"): rec["genre"] = mq["genre"]
        if mq.get("yt"): rec["sameAs"] = mq["yt"]
        if _duree_iso(mq.get("duree")): rec["duration"] = _duree_iso(mq["duree"])
        items.append({"@type": "ListItem", "position": i, "item": rec})
    return _ld({"@context": "https://schema.org", "@type": "MusicAlbum", "name": "Marcher sur un fil", "byArtist": {"@type": "MusicGroup", "name": "Delideal", "url": SITE + "/"},
                "@id": SITE + "/album.html#album", "inLanguage": "fr", "url": SITE + "/album.html", "sameAs": ALBUM_YT,
                "description": f"{NOMBRES_MIN.get(len(items), str(len(items)))} chansons dont les paroles sont les poèmes de Delideal, tirés du recueil Marcher sur un fil.", "numTracks": len(items), "isBasedOn": {"@type": "Book", "name": FRONT["title"], "url": SITE + "/le-livre.html"},
                "track": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}})

def jsonld_poeme(P, e):
    d = {"@context": "https://schema.org", "@type": "CreativeWork", "additionalType": "Poem", "name": e["title"], "genre": "Poésie", "inLanguage": "fr",
         "author": AUTEUR_LD, "copyrightHolder": AUTEUR_LD, "url": f'{SITE}/poemes/{e["slug"]}.html', "isAccessibleForFree": True,
         "isPartOf": {"@type": "Book", "name": FRONT["title"], "url": SITE + "/le-livre.html"}}
    if e.get("date") and len(e["date"]) == 10:
        j, m, a = e["date"].split("/"); d["datePublished"] = f"{a}-{m}-{j}"
    return _ld(d)

def page(name, title, description, body, rel="", robots="index,follow", ogtype="website", head_plus=""):
    canonical = SITE + "/" + ("" if name == "index.html" else name)
    head_extra = jsonld_livre() if name in ("index.html", "le-livre.html") else ""
    if name == "index.html": head_extra += jsonld_auteur()
    if name in ("musique.html", "album.html"): head_extra += jsonld_chansons()
    head_extra += head_plus
    return (HEAD.format(title=esc(title), description=esc(description), robots=robots, ogtype=ogtype,
                        canonical=canonical, rel=rel, v=VERSION, nav=nav_html(rel), head_extra=head_extra)
            + body.strip("\n") + "\n"
            + FOOT.format(year=date.today().year, rel=rel, pf=PF_AUTEUR, TIPEEE=TIPEEE, INSTAGRAM=INSTAGRAM, FACEBOOK=FACEBOOK, CHAINE_YT=CHAINE_YT))

# ---------------------------------------------------------------- recueil
R = json.loads((ROOT / "outils" / "recueil.json").read_text(encoding="utf-8"))
FRONT, PARTS = R["front"], R["parts"]
for _P in PARTS:                       # les textes marqués "retired" restent dans les données mais ne sont pas publiés
    _P["poems"] = [e for e in _P["poems"] if not e.get("retired")]
ALL = [(P, e) for P in PARTS for e in P["poems"]]
NOMBRES_MIN = {5: "Cinq", 6: "Six", 7: "Sept", 8: "Huit", 9: "Neuf", 10: "Dix"}
NOMBRES = {49: "Quarante-neuf", 50: "Cinquante", 51: "Cinquante et un", 52: "Cinquante-deux", 53: "Cinquante-trois", 54: "Cinquante-quatre", 55: "Cinquante-cinq", 56: "Cinquante-six", 57: "Cinquante-sept", 58: "Cinquante-huit"}

def pf_url(e):
    return f"https://www.poeme-france.com/auteur/delideal/texte-{e['pf']}" if e.get("pf") else None

MOIS_FR = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]

def date_longue(d):
    j, m, a = d.split("/")
    return f'{int(j)}{"er" if int(j) == 1 else ""} {MOIS_FR[int(m) - 1]} {a}'

def source_line(e, rel=""):
    """Une ligne discrète sous le poème : la date de première publication, la page d'origine, la copie d'archive."""
    if e.get("pf"):
        wb = f'https://web.archive.org/web/2026/{pf_url(e)}'
        return (f'<p class="source">Publié le {date_longue(e["date"])} sur <a href="{pf_url(e)}" rel="noopener">poème-france</a> · '
                f'<a href="{wb}" rel="noopener">copie d’archive</a></p>')
    return '<p class="source">Inédit : ce texte ne figure que dans le recueil.</p>'

def render_blocks(e):
    kind = e.get("kind", "verse")
    out = []
    if kind == "verse":
        acro = bool(e.get("acrostiche"))
        def vers(l):
            if acro and l and l[0].isalpha():
                return '<strong class="acro-l">' + esc(l[0]) + '</strong>' + esc(l[1:])
            return esc(l)
        for b in e["blocks"]:
            out.append('<p class="strophe">' + "<br>\n".join(vers(l) for l in b) + "</p>")
        return '<div class="poeme' + (' acrostiche' if acro else '') + '">\n' + "\n".join(out) + "\n</div>"
    if kind == "prose":
        for b in e["blocks"]:
            for l in b:
                out.append("<p>" + esc(l) + "</p>")
        return '<div class="prose">\n' + "\n".join(out) + "\n</div>"
    if kind == "theatre":
        for b in e["blocks"]:
            for l in b:
                t = l.strip()
                if t.startswith("Acte ") or t in ("Introduction", "Conclusion") or t.startswith("Suite et Fin"):
                    out.append(f"<h2>{esc(t)}</h2>")
                elif t.startswith("Scène "):
                    out.append(f"<h3>{esc(t)}</h3>")
                elif t.startswith("(") and t.endswith(")"):
                    out.append(f'<p class="didascalie">{esc(t)}</p>')
                elif t.endswith(":") and len(t) < 40:
                    out.append(f'<p class="personnage">{esc(t)}</p>')
                else:
                    out.append(f'<p class="replique">{esc(t)}</p>')
        return '<div class="theatre">\n' + "\n".join(out) + "\n</div>"
    raise ValueError(kind)

NOTE_MAQUETTE = "Texte de l’auteur, mot pour mot ; musique et voix produites avec un outil d’intelligence artificielle, sur ses consignes de style. Une maquette, en attendant de vrais artistes."
NB_ENREG = {2: "deux", 3: "trois", 4: "quatre"}.get(len(R.get("enregistrements_auteur", [])), str(len(R.get("enregistrements_auteur", []))))
ALBUM_YT = R.get("album_youtube", "")
CHAINE_YT = R.get("chaine_youtube", "https://www.youtube.com/channel/UChkfuRji-BmuCQgQiuygCog")
PLATEFORMES = "YouTube Music, Spotify, Deezer, Apple Music, Amazon Music"

def music_block(e, rel=""):
    m = e.get("music")
    if not m:
        return ""
    if m.get("kind") in ("piano", "auteur"):
        ici = f'<a href="{rel}musique.html#chanson-{m["chanson"]}">écouter ici</a> · ' if m.get("mp3") else ""
        autre = f' · <a href="{m["yt2"]}" rel="noopener">{esc(m.get("label2", "autre version"))}</a>' if m.get("yt2") else ""
        t = f'{esc(m["label"])} : {ici}<a href="{m["yt"]}" rel="noopener">écouter sur YouTube</a>{autre}.'
        return f'<p class="musique-ligne">♪ {t}</p>'
    ecoute = (f'<a href="{m["yt"]}" rel="noopener">écouter sur YouTube</a>' if m.get("yt")
              else f'<a href="{rel}musique.html#chanson-{m["chanson"]}">écouter ici</a>')
    t = (f'{esc(m["label"])} : {ecoute} · '
         f'<a href="{rel}musique.html#chanson-{m["chanson"]}">le texte de la chanson</a>.')
    return f'<p class="musique-ligne">♪ {t}</p>'

def poem_page(i):
    P, e = ALL[i]
    rel = "../"
    prev_ = ALL[i - 1] if i > 0 else None
    next_ = ALL[i + 1] if i + 1 < len(ALL) else None
    body = [f'<p class="partie-label"><a href="{rel}poemes.html#partie-{P["num"]}">{P["num"]} · {esc(P["title"])}</a></p>',
            f'<h1 class="titre-fil">{esc(e["title"])}</h1>', '<div class="fil" aria-hidden="true"></div>']
    if e.get("dedicace"):
        body.append(f'<p class="sous-titre">{esc(e["dedicace"])}</p>')
    body.append(render_blocks(e))
    if e.get("note_avant"):
        body.append(f'<p class="note-auteur" id="note">{esc(e["note_avant"])}</p>')
    if e.get("note"):
        body.append(f'<p class="note-auteur" id="note">{esc(e["note"])}</p>')
    body.append(music_block(e, rel))
    body.append(source_line(e, rel))
    body.append(partage_html(f'{SITE}/poemes/{e["slug"]}.html', f'« {e["title"]} », un poème de Delideal', "Partager", "Un poème, ça se donne. Si celui-ci vous a touché, passez-le à quelqu’un."))
    nav = ['<nav class="poeme-nav" aria-label="Poème précédent et suivant">']
    nav.append(f'<a class="prec" href="{rel}poemes/{prev_[1]["slug"]}.html">← {esc(prev_[1]["title"])}</a>' if prev_ else "<span></span>")
    nav.append(f'<a class="sommaire" href="{rel}poemes.html">Sommaire</a>')
    nav.append(f'<a class="suiv" href="{rel}poemes/{next_[1]["slug"]}.html">{esc(next_[1]["title"])} →</a>' if next_ else "<span></span>")
    nav.append("</nav>")
    body.append("\n".join(nav))
    debut = " ".join(l.strip() for l in e["blocks"][0][:2]) if e.get("blocks") else ""
    if len(debut) > 120: debut = debut[:118].rsplit(" ", 1)[0] + "…"
    annee = e["date"][-4:] if e.get("date") else ""
    desc = (f'« {e["title"]} », poème de Delideal' + (f' ({annee})' if annee else "") + (f' : « {debut} »' if debut else "")
            + f' Recueil Marcher sur un fil, {P["title"]}.' + (" Aussi en chanson." if e.get("music") else ""))
    return page(f'poemes/{e["slug"]}.html', f'{e["title"]}, poème de Delideal', desc, "\n".join(body), rel=rel, ogtype="article", head_plus=jsonld_poeme(P, e))

def sommaire_page():
    body = ['<h1 class="titre-fil">Les poèmes</h1>', '<div class="fil" aria-hidden="true"></div>',
            f'<p class="sous-titre">{esc(FRONT["title"])} — {esc(FRONT["subtitle"])}</p>',
            f'<p class="note">{NOMBRES.get(len(ALL), len(ALL))} textes en six parties, dans l’ordre du recueil.</p>']
    for P in PARTS:
        body.append(f'<section class="partie" id="partie-{P["num"]}">')
        body.append(f'<p class="num-partie">{P["num"]}</p><h2>{esc(P["title"])}</h2>')
        if P.get("chapeau"):
            body.append(f'<p class="chapeau vers">{chapeau_html(P)}</p>')
        body.append('<ol class="liste-poemes deux">')
        for e in P["poems"]:
            tag = ""
            if e.get("music"):
                tag = ' <span class="etiquette">musique</span>'
            body.append(f'<li><a href="poemes/{e["slug"]}.html">{esc(e["title"])}</a>{tag}</li>')
        body.append("</ol></section>")
    return page("poemes.html", "Les poèmes — Delideal",
                "Tous les poèmes du recueil Marcher sur un fil, en six parties, avec leur date de première publication.", "\n".join(body))

def credits_page():
    n_ined = sum(1 for _, e in ALL if not e.get("pf"))
    ined = {0: "", 1: " Un texte est inédit : il ne figure que dans le recueil.", 2: " Deux textes sont inédits : ils ne figurent que dans le recueil."}.get(n_ined, f" {n_ined} textes sont inédits.")
    body = ['<h1 class="titre-fil">Crédits</h1>', '<div class="fil" aria-hidden="true"></div>',
            '<h2>Les textes</h2>',
            '<p>Tous les textes de ce site sont de Delideal. Écrits à partir de l’an 2000, ils ont été publiés entre octobre 2014 et décembre 2023 sur '
            f'<a href="{PF_AUTEUR}" rel="noopener">poeme-france.com</a>, un site tiers qui fixe la date et l’heure de mise en ligne de chaque texte et conserve '
            f'les commentaires des lecteurs de l’époque : quarante-sept des quarante-neuf textes y étaient en ligne avant novembre 2022, c’est-à-dire avant que les outils d’écriture par intelligence artificielle existent pour le public. Sous chaque poème, une ligne donne sa date de première publication, le lien vers la page d’origine et le lien '
            f'vers sa copie conservée par Internet Archive.{ined}</p>',
            f'<p class="note">La première page de la liste de l’auteur sur poeme-france.com est conservée par Internet Archive depuis <a href="{ARCHIVE}" rel="noopener">septembre 2025</a> ; les pages des textes sont archivées depuis octobre 2026.</p>',
            '<h2>La préface</h2>', f'<p>La préface est de {esc(FRONT["prefacier"])}, {esc(FRONT["prefacier_qualite"])}. Elle se lit sur la page <a href="le-livre.html#preface">Le livre</a>, et ouvre le recueil.</p>',
            '<h2>Neuf vers</h2>', f'<p>Le texte qui ferme le recueil, « {esc(FRONT["envoi_titre"])} », un acrostiche, est d’Isabelle Jespersen. Il se lit lui aussi sur la page <a href="le-livre.html#envoi">Le livre</a>.</p>',
            '<h2>Les musiques</h2>',
            '<p>Les chansons « Le Lac en Hiver », « Ma Muse Onirique », « Éclaire mes nuits ! », « Méditations », « Marcher sur un fil », « Oulà… », « Nuit d’ivresse », « Âme rebelle » et « Émetteur ? » (2026) ont été produites avec des outils d’intelligence artificielle sur les textes de l’auteur, mot pour mot, à partir de consignes de style écrites par lui : ce sont des maquettes, présentées comme telles, en attendant de vrais artistes. '
            f'Elles sont diffusées sous le nom Delideal sur <a href="{CHAINE_YT}" rel="noopener">YouTube</a> et sur {PLATEFORMES}, et réunies avec leurs textes sur la page <a href="musique.html">Musique</a>. '
            'L’auteur a aussi chanté lui-même deux de ses poèmes et improvisé au piano ; ces enregistrements plus anciens ne sont pas mis en avant ici.</p>',
            '<h2>Le livre</h2>',
            f'<p>Le recueil existe en PDF (à lire, à imprimer) sur <a href="le-livre.html">la page du livre</a>' + (f', et en EPUB <a href="{AMAZON}" rel="noopener">sur Amazon</a>.</p>' if AMAZON else ' ; l’édition EPUB, sur Amazon, est à paraître.</p>')]
    return page("credits.html", "Crédits — Delideal", "Crédits des textes et des musiques de Delideal ; dates et sources de chaque texte.", "\n".join(body))

def taille(path):
    f = ROOT / path
    return (f"{f.stat().st_size / 1e6:.1f} Mo").replace(".", ",") if f.exists() else ""

def pages_pdf(path):
    try:
        from pypdf import PdfReader
        return len(PdfReader(str(ROOT / path)).pages)
    except Exception:
        return None

def telecharger_html(rel=""):
    pdf, imp, epub = "livre/marcher-sur-un-fil.pdf", "livre/marcher-sur-un-fil-impression.pdf", "livre/marcher-sur-un-fil.epub"
    n = pages_pdf(pdf)
    return (f'<p>Le recueil complet, tel qu’il se lit ici :</p><ul class="liens">'
            f'<li><a href="{rel}{pdf}">PDF à lire sur écran</a> — {n} pages, liens actifs vers les chansons, les musiques et les sources ({taille(pdf)})</li>'
            f'<li><a href="{rel}{imp}">PDF à imprimer</a> — format A5, recto-verso, prêt pour l’impression ({taille(imp)})</li>'
            f'</ul>')

def chapeau_html(P):
    return "<br>\n".join(esc(l) for l in P.get("chapeau", "").split("\n"))

MAQUETTES = R.get("maquettes", [])
# Les textes devenus chansons : chaque texte est compté une seule fois, même s'il nourrit deux chansons.
SOURCES_CHANSONS = sorted({sl for mq in MAQUETTES for sl in mq.get("sources", [])})
NOMBRES_SOURCES = {11: "Onze", 12: "Douze", 13: "Treize", 14: "Quatorze", 15: "Quinze", 16: "Seize", 17: "Dix-sept", 18: "Dix-huit", 19: "Dix-neuf", 20: "Vingt"}
N_SOURCES = NOMBRES_SOURCES.get(len(SOURCES_CHANSONS), NOMBRES_MIN.get(len(SOURCES_CHANSONS), str(len(SOURCES_CHANSONS))))
# La chanson mise à la une de l'accueil : clé "a_la_une" de recueil.json (à défaut, la première). Il lui faut img/<slug>-large.jpg (1280 × 720), un mp3 et un lien YouTube.
UNE = next((mq for mq in MAQUETTES if mq["slug"] == R.get("a_la_une")), MAQUETTES[0])
UNE_ORIGINE = {1: "un poème devenu chanson", 2: "deux poèmes réunis en une chanson", 3: "trois poèmes réunis en une chanson"}[len(UNE["sources"])]
TITRES = {e["slug"]: e["title"] for _, e in ALL}

CHANSONS = R.get("chansons", [])

def paroles_blocs(secs):
    """Paroles en strophes ; les marqueurs Suno (Verse, Chorus…) ne sont pas affichés, les titres des méditations le sont."""
    out = []
    for sec in secs:
        suno = sec["label"].split()[0].lower() in ("strophe", "refrain", "pont", "couplet", "intro", "outro", "verse", "chorus", "bridge")
        if not suno and len(secs) > 1:
            out.append(f'<p class="paroles-label">{esc(sec["label"])}</p>')
        strophe = []
        for ln in sec["lines"]:
            if ln.strip() == "":
                if strophe: out.append('<p class="strophe">' + "<br>".join(strophe) + '</p>'); strophe = []
            else:
                strophe.append(esc(ln))
        if strophe: out.append('<p class="strophe">' + "<br>".join(strophe) + '</p>')
    return "".join(out)

def chanson_bloc(slug, titre, etiquette, ecoute, origine, paroles_html=None, renvoi=None, note=None, audio=None, versions=None, principale=None, anciens=None):
    """Un bloc par chanson : titre, nature, écoute, origine, puis le texte complet (ou le renvoi au poème)."""
    # anciens : anciennes adresses de la chanson (ancres), gardées pour que les liens déjà diffusés arrivent toujours ici
    h = [f'<article class="chanson" id="chanson-{slug}">' + "".join(f'<span id="chanson-{a}"></span>' for a in (anciens or [])) + f'<h3>{esc(titre)}</h3>',
         f'<p class="chanson-meta">{etiquette} · {ecoute}' + (f' · {origine}' if origine else "") + '</p>']
    if audio:
        h.append(f'<audio controls preload="none" src="{audio}" style="width:100%; margin:.4rem 0 .6rem">Votre navigateur ne lit pas l’audio : <a href="{audio}">télécharger le mp3</a>.</audio>')
    for v in (versions or []):
        # une version sans mp3 sur le site s'écoute sur YouTube ; "mention" : une phrase de l'auteur sur cette version
        if v.get("mp3"):
            ou = ', à écouter ici' + (f' ou <a href="{v["yt"]}" rel="noopener">sur YouTube</a>' if v.get("yt") else "") + '.'
        else:
            ou = f', à écouter <a href="{v["yt"]}" rel="noopener">sur YouTube</a>' + (' · en vente et en écoute sur les plateformes' if v.get("plateformes") else "") + '.'
        h.append(f'<p class="chanson-meta"><strong>Autre version : {esc(v["label"])}</strong>' + (f' ({esc(v["duree"])})' if v.get("duree") else "") + ou
                 + (f' {esc(v["mention"])}' if v.get("mention") else "")
                 + (f' La première est chantée par une {esc(principale)}.' if principale else "") + ' Laquelle préférez-vous ? <a href="index.html#votre-avis">Donnez votre avis</a>.</p>'
                 + (f'<audio controls preload="none" src="{v["mp3"]}" style="width:100%; margin:.2rem 0 .6rem">Votre navigateur ne lit pas l’audio : <a href="{v["mp3"]}">télécharger le mp3</a>.</audio>' if v.get("mp3") else ""))
    if note:
        h.append(f'<p class="note-auteur">{esc(note)}</p>')
    if paroles_html:
        h.append(f'<details class="paroles"><summary>Le texte</summary><div class="paroles-texte">{paroles_html}</div></details>')
    elif renvoi:
        h.append(f'<p class="chanson-texte-renvoi">Le texte : {renvoi}</p>')
    h.append('</article>')
    return "".join(h)

def musique_blocs():
    by = {e["slug"]: e for _, e in ALL}
    def lien(sl):
        e = by.get(sl); return f'<a href="poemes/{sl}.html">{esc(e["title"])}</a>' if e else esc(sl)
    yt = lambda u, t="écouter sur YouTube": f'<a href="{u}" rel="noopener">{t}</a>'
    out = [f'<p>{N_SOURCES} de mes textes sont devenus des chansons. Elles forment un même album, « Marcher sur un fil », né du recueil du même nom, à écouter d’une traite <a href="{ALBUM_YT}" rel="noopener">sur YouTube</a>. Cinq sont déjà en vente et en écoute, sous le nom Delideal, sur {PLATEFORMES} ; les plus récentes s’écoutent d’abord ici et sur <a href="{CHAINE_YT}" rel="noopener">ma chaîne YouTube</a>. '
           'Les paroles sont mes poèmes, mot pour mot, parfois deux ou trois textes assemblés ; la musique et la voix ont été produites avec un outil d’intelligence artificielle, '
           'à partir de consignes de style écrites par moi. Ce sont des maquettes, abouties mais des maquettes : ce que j’espère, c’est que de vrais artistes, musiciennes et musiciens, '
           'chanteuses et chanteurs, s’emparent un jour de ces textes pour les jouer et les chanter. Si l’un d’eux vous parle, <a href="contact.html">écrivez-moi</a>.</p>'
           '<p class="note">L’album, et comment l’écouter : <a href="album.html">delideal.art/album</a>.</p>'
           f'<p class="note">Pour ne pas manquer la suivante : <a href="{CHAINE_YT}?sub_confirmation=1" rel="noopener">s’abonner à la chaîne YouTube</a>.</p>'
           f'<p class="note">En bas de page, {NB_ENREG} enregistrements plus anciens, joués par moi.</p>']
    for mq in MAQUETTES:
        n = len(mq["sources"])
        origine = ("sur le texte intégral de " if n == 1 else "à partir de deux textes : " if n == 2 else "à partir de trois textes : ") + ", ".join(lien(sl) for sl in mq["sources"])
        src_e = by.get(mq["sources"][0]) if n == 1 else None
        paroles = paroles_blocs(mq["paroles"]) if mq.get("paroles") else (render_blocks(src_e).replace('class="poeme', 'class="poeme paroles-poeme') if src_e else None)
        note = src_e["note"] if (mq.get("note") and src_e and src_e.get("note")) else None
        lecteur = mq.get("mp3") if mq.get("lecteur") else None
        ici = "à écouter ici" + (f' ({mq["duree"]})' if mq.get("duree") else "")
        ecoute = (ici + " · " + yt(mq["yt"], "voir la vidéo sur YouTube")) if (lecteur and mq.get("yt")) else (yt(mq["yt"]) if mq.get("yt") else ici)
        if mq.get("genre"): ecoute = f'{esc(mq["genre"])} · {ecoute}'
        if mq.get("plateformes"): ecoute += " · en vente et en écoute sur les plateformes"
        out.append(chanson_bloc(mq["slug"], mq["title"], 'Maquette', ecoute, origine, paroles_html=paroles, note=note, audio=lecteur, versions=mq.get("versions"), principale=mq.get("version_principale"), anciens=mq.get("anciens_slugs")))
    enregs = R.get("enregistrements_auteur", [])
    if enregs:
        out.append('<h2 id="enregistrements">Par l’auteur</h2>'
                   '<p>Des enregistrements plus anciens, amateurs, joués par moi, sans intelligence artificielle.</p>')
    for en in enregs:
        src_e = by.get(en["sources"][0])
        paroles = render_blocks(src_e).replace('class="poeme', 'class="poeme paroles-poeme') if (en.get("texte") and src_e) else None
        origine = ("sur le texte intégral de " if en.get("texte") else "autour du poème ") + lien(en["sources"][0])
        out.append(chanson_bloc(en["slug"], en["title"], f'{esc(en["label"])} <span class="etiquette">{esc(en["annee"])}</span>', yt(en["yt"]) + (f' · <a href="{en["yt2"]}" rel="noopener">{esc(en.get("label2", "autre version"))}</a>' if en.get("yt2") else ""), origine, paroles_html=paroles, audio=en.get("mp3")))
    return "".join(out)

def a_ecouter_html():
    """Accueil : la chanson mise en avant (la première des maquettes), avec son lecteur."""
    mq = MAQUETTES[0]
    by = {e["slug"]: e for _, e in ALL}
    srcs = ", ".join(f'<a href="poemes/{sl}.html">{esc(by[sl]["title"])}</a>' for sl in mq["sources"] if sl in by)
    audio = (f'<audio controls preload="none" src="{mq["mp3"]}" style="width:100%; margin:.5rem 0 .4rem">Votre navigateur ne lit pas l’audio : <a href="{mq["mp3"]}">télécharger le mp3</a>.</audio>'
             if mq.get("mp3") else f'<p><a href="{mq["yt"]}" rel="noopener">Écouter sur YouTube</a></p>')
    return (f'<div class="a-ecouter"><p class="a-ecouter-titre">« {esc(mq["title"])} »' + (f' <span class="etiquette">{esc(mq["duree"])}</span>' if mq.get("duree") else "") + '</p>'
            f'{audio}<p class="a-ecouter-note">Trois poèmes réunis en une chanson : {srcs}. '
            f'<a href="musique.html#chanson-{mq["slug"]}">Le texte complet</a>' + (f' · <a href="{mq["yt"]}" rel="noopener">la vidéo avec les paroles, sur YouTube</a>' if mq.get("yt") else "") + f'. {NOTE_MAQUETTE}</p></div>')

def chansons_accueil():
    """Liste courte des chansons pour l'accueil."""
    items = [f'<li><a href="musique.html#chanson-{mq["slug"]}">{esc(mq["title"])}</a> <span class="etiquette">{esc(mq.get("genre") or "maquette")}</span></li>' for mq in MAQUETTES]
    return '<ul class="liste-poemes deux chansons-accueil">' + "".join(items) + '</ul>'

def partage_html(url, texte, label="Partager", mot=""):
    """Liens de partage sans script tiers ni traceur : simples adresses de partage des réseaux."""
    from urllib.parse import quote
    u, t = quote(url, safe=""), quote(texte, safe="")
    intro = f'<span class="partage-mot">{mot}</span> ' if mot else ""
    return (f'<p class="partage">{intro}<span class="partage-label">{label} :</span> '
            f'<a href="https://www.facebook.com/sharer/sharer.php?u={u}" rel="noopener" target="_blank">Facebook</a> · '
            f'<a href="https://wa.me/?text={t}%20{u}" rel="noopener" target="_blank">WhatsApp</a> · '
            f'<a href="https://twitter.com/intent/tweet?text={t}&url={u}" rel="noopener" target="_blank">X</a> · '
            f'<a href="mailto:?subject={t}&body={t}%0A{u}">courriel</a> · '
            f'<a href="#" class="copier" data-url="{esc(url)}">copier le lien</a></p>')

def premiere_phrase(t):
    import re as _re
    m = _re.match(r"(.+?[.!?])(\s|$)", t)
    return m.group(1) if m else t

def preface_html():
    return "".join(f'<span class="acro"><strong>{esc(l[0])}</strong>{esc(l[1:])}</span>' for l in FRONT["preface"]["lines"])

def sommaire_livre_html(rel=""):
    out = ['<ol class="sommaire-livre">']
    for P in PARTS:
        out.append(f'<li><span class="num">{P["num"]}</span><span class="titre"><a href="{rel}poemes.html#partie-{P["num"]}">{esc(P["title"])}</a></span>'
                   f'<span class="teaser">{esc(P.get("chapeau", "").split(chr(10))[0])}</span></li>')
    out.append('</ol>')
    return "".join(out)

def cartes_html(rel=""):
    pdf, imp = "livre/marcher-sur-un-fil.pdf", "livre/marcher-sur-un-fil-impression.pdf"
    n = pages_pdf(pdf)
    if AMAZON:
        epub = f'<a class="carte" href="{AMAZON}" rel="noopener"><strong>EPUB · {PRIX}</strong><span>Le recueil complet, avec les chansons · Kindle, liseuses et téléphones, sur Amazon</span></a>'
    else:
        epub = f'<span class="carte carte-attente"><strong>EPUB · à paraître</strong><span>Nouvelle édition bientôt sur Amazon, pour Kindle, liseuses et téléphones · {PRIX}</span></span>'
    return (f'<div class="cartes">'
            f'<a class="carte" href="{rel}{pdf}"><strong>PDF à lire</strong><span>{n} pages, liens vers les chansons, les musiques et les sources · {taille(pdf)}</span></a>'
            f'<a class="carte" href="{rel}{imp}"><strong>PDF à imprimer</strong><span>Format A5, recto-verso, prêt pour l’impression · {taille(imp)}</span></a>'
            f'{epub}</div>')

def livre_page():
    pref = preface_html()
    body = [f'<h1 class="titre-fil">{esc(FRONT["title"])}</h1>', '<div class="fil" aria-hidden="true"></div>',
            f'<p class="sous-titre">{esc(FRONT["subtitle"])}</p>',
            '<p>Des textes écrits depuis l’an 2000, publiés entre 2014 et 2023, rassemblés en six parties. Quasi tous ont été mis en ligne bien avant les outils d’écriture par intelligence artificielle : chaque poème porte sa date de première publication sur un site tiers, avec sa copie d’archive (voir les <a href="credits.html">crédits</a>). Un éditeur est intéressé, et même volontaire : cela reste à concrétiser. En attendant, il se lit ici en entier, se télécharge en PDF, et ' + (f'existe en EPUB pour liseuses, <a href="{AMAZON}" rel="noopener">sur Amazon</a>.</p>' if AMAZON else 'paraîtra bientôt en EPUB pour liseuses, sur Amazon.</p>'), cartes_html(),
            '<section class="panel"><h2>Dédicace</h2>', f'<p class="dedicace">{esc(FRONT["dedicace"])}</p>', '</section>',
            '<section class="panel"><h2>Exergue</h2>']
    for l in FRONT["ouverture"]:
        body.append(f'<p class="citation">{esc(l)}</p>')
    body.append('</section>')
    PT = FRONT.get("preface_texte")
    if PT:
        body.append(f'<section class="panel" id="preface"><h2>{esc(PT["titre"])}</h2><p class="note">Par {esc(FRONT["prefacier"])}, {esc(FRONT["prefacier_qualite"])}.</p>'
                    f'<details class="depliable"><summary>Lire la préface</summary><div class="prose-livre">'
                    + "".join(f'<p>{esc(x)}</p>' for x in PT["paragraphs"]) + f'<p class="signature">{esc(PT["sign"])}</p></div></details></section>')
    body.append('<h2>Les six parties</h2><ol class="liste-poemes parties">')
    for P in PARTS:
        body.append(f'<li><a href="poemes.html#partie-{P["num"]}">{P["num"]}. {esc(P["title"])}</a> <span class="annee">{len(P["poems"])} textes</span></li>')
    body.append('</ol>')
    body.append(f'<section class="panel" id="envoi"><h2>{esc(FRONT["envoi_titre"])}</h2><p class="note">Le texte qui ferme le livre, après la sixième partie.</p><p class="preface">{pref}</p><p class="signature">{esc(FRONT["preface"]["sign"])}</p></section>')
    body.append('<p><a href="poemes.html">Commencer la lecture</a> · <a href="soutenir.html">Soutenir l’édition du livre</a></p>')
    if FRONT.get("remerciements"):
        body.append(f'<details class="depliable discret" id="remerciements"><summary>Remerciements</summary>'
                    f'<div class="prose-livre">' + "".join(f'<p>{esc(x)}</p>' for x in re.split(r'(?<=[.»]) (?=Je remercie )', FRONT["remerciements"])) + '</div></details>')
    body.append(partage_html(f'{SITE}/le-livre.html', "Marcher sur un fil, le recueil de Delideal", "Partager", "Un livre qui n’est pas encore imprimé se transmet comme ça : de main en main."))
    return page("le-livre.html", "Le livre — Marcher sur un fil",
                "Marcher sur un fil, fragments de sensibilité bipolaire : le recueil de Delideal.", "\n".join(body))

# ---------------------------------------------------------------- pages fixes
first = ALL[0][1]
TITRE = [e for _, e in ALL if e["slug"] == "marcher-sur-un-fil"][0]

# ---------------------------------------------------------------- maquette du nouvel accueil (aperçu, non référencé)
GENRES = {"amour-platonique": "trip-hop sensuel", "oula": "punk rock", "le-lac-en-hiver": "chanson", "nuit-divresse": "rock", "marcher-sur-un-fil": "rap", "ma-muse-onirique": "musique du monde",
          "meditations": "méditation", "ame-rebelle": "punk", "eclaire-mes-nuits": "opérette romantique", "emetteur": "rock"}

def accueil_v2(rel="../", avis=False):
    by = {e["slug"]: e for _, e in ALL}
    first = ALL[0][1]; une = UNE
    n_txt = NOMBRES.get(len(ALL), str(len(ALL))); n_ch = NOMBRES_MIN.get(len(MAQUETTES), str(len(MAQUETTES)))
    parties = "".join(f'<a class="v2-partie" href="{rel}poemes.html#partie-{P["num"]}"><span class="num">{P["num"]}</span>'
                      f'<strong>{esc(P["title"])}</strong><span>{esc(P.get("chapeau", "").split(chr(10))[0])}</span></a>' for P in PARTS)
    # la première chanson en tête de gondole : sur grand écran, un bandeau sur toute la largeur (img/<slug>-bandeau.jpg), les autres en rangées de trois
    def vignette(i, mq):
        alt = f'« {esc(mq["title"])} », chanson de Delideal'
        carre = f'<img src="{rel}img/{mq["slug"]}.jpg?v={VERSION}" alt="{alt}" loading="lazy" width="480" height="480">'
        tete = i == 0 and (len(MAQUETTES) - 1) % 3 == 0 and (ROOT / "img" / f'{mq["slug"]}-bandeau.jpg').exists()
        img = f'<picture><source media="(min-width:861px)" srcset="{rel}img/{mq["slug"]}-bandeau.jpg?v={VERSION}">{carre}</picture>' if tete else carre
        return (f'<a class="v2-chanson{" tete" if tete else ""}" href="{rel}musique.html#chanson-{mq["slug"]}">{img}'
                f'<strong>{esc(mq["title"])}</strong><span>{esc(GENRES.get(mq["slug"], "chanson"))}</span></a>')
    chansons = "".join(vignette(i, mq) for i, mq in enumerate(MAQUETTES))
    enregs = " · ".join(f'<a href="{rel}musique.html#chanson-{en["slug"]}">{esc(en["title"])}</a>' for en in R.get("enregistrements_auteur", []))
    srcs = ", ".join(f'<a href="{rel}poemes/{sl}.html">{esc(by[sl]["title"])}</a>' for sl in une["sources"])
    AVIS = f"""<section class="v2-bloc v2-avis" id="votre-avis">
  <h2>Votre avis</h2>
  <p class="v2-chapo">« Éclaire mes nuits ! » existe en deux versions, chantées par une voix de femme et par une voix d’homme. Dites-moi laquelle vous préférez : votre choix comptera pour la suite.</p>
  <div class="v2-versions">
    <div class="v2-version"><strong>« Éclaire mes nuits ! », voix de femme</strong><span><a href="{rel}musique.html#chanson-eclaire-mes-nuits">Écouter</a></span><button type="button" class="v2-btn" data-vote="Éclaire mes nuits !, voix de femme" data-goatcounter-click="avis-delirusions-voix-de-femme">Je préfère celle-ci</button></div>
    <div class="v2-version"><strong>« Éclaire mes nuits ! », voix d’homme</strong><span><a href="{rel}musique.html#chanson-eclaire-mes-nuits">Écouter</a></span><button type="button" class="v2-btn" data-vote="Éclaire mes nuits !, voix d’homme" data-goatcounter-click="avis-delirusions-voix-d-homme">Je préfère celle-ci</button></div>
  </div>
  <p class="v2-merci" id="v2-merci" hidden>Merci, c’est noté.</p>
  <p class="v2-entrees">Vous pouvez aussi le dire en commentaire sur YouTube, ou <a href="{rel}contact.html">m’écrire</a>.</p>
</section>""" if avis else ""
    return f"""
<div class="v2">
<section class="v2-hero">
  <div class="v2-hero-texte">
    <p class="v2-surtitre">Delideal · poèmes et chansons</p>
    <h1>{esc(FRONT["title"])}</h1>
    <div class="fil" aria-hidden="true"></div>
    <p class="v2-sous-titre">{esc(FRONT["subtitle"])}</p>
    <p class="v2-accroche">{n_txt} textes écrits à partir de l’an 2000, à lire ici librement. {N_SOURCES} sont devenus des chansons.</p>
    <p class="v2-boutons"><a class="v2-btn plein" href="{rel}poemes.html">Lire les poèmes</a> <a class="v2-btn" href="{rel}album.html">Écouter l’album</a></p>
  </div>
  <figure class="v2-une">
    <a href="{une["yt"]}" rel="noopener" aria-label="Voir « {esc(une["title"])} » sur YouTube"><img src="{rel}img/{une["slug"]}-large.jpg" alt="« {esc(une["title"])} », la vidéo avec les paroles" width="1280" height="720"><span class="v2-play" aria-hidden="true">▶</span></a>
    <figcaption><span class="v2-etiquette">À la une</span> « {esc(une["title"])} », {UNE_ORIGINE} : {srcs}.</figcaption>
    <audio controls preload="none" src="{rel}{une["mp3"]}">Votre navigateur ne lit pas l’audio : <a href="{rel}{une["mp3"]}">télécharger le mp3</a>.</audio>
  </figure>
</section>

<section class="v2-portes" aria-label="Par où commencer">
  <a class="v2-porte" href="{rel}poemes.html"><span class="v2-porte-titre">Lire</span><span>{len(ALL)} poèmes en six parties, de l’enfance à la dernière sagesse. Chacun avec sa date et sa source.</span><span class="v2-lien">Le sommaire</span></a>
  <a class="v2-porte" href="{rel}musique.html"><span class="v2-porte-titre">Écouter</span><span>{n_ch} chansons nées des poèmes, avec leurs paroles complètes. Et {NB_ENREG} enregistrements de l’auteur.</span><span class="v2-lien">La musique</span></a>
  <a class="v2-porte" href="{rel}le-livre.html"><span class="v2-porte-titre">Emporter</span><span>Le recueil en PDF à lire ou à imprimer, gratuitement, et en livre numérique Kindle sur Amazon.</span><span class="v2-lien">Le livre</span></a>
</section>

<section class="v2-bloc">
  <h2>Les six parties</h2>
  <div class="v2-parties">{parties}</div>
  <p class="v2-entrees">Par le début : <a href="{rel}poemes/{first["slug"]}.html">{esc(first["title"])}</a>. Par le cœur : <a href="{rel}poemes/marcher-sur-un-fil.html">Marcher sur un fil</a> ou <a href="{rel}poemes/dsm-story.html">DSM Story</a>.</p>
  <p class="v2-entrees">Le recueil s’ouvre sur une <a href="{rel}le-livre.html#preface">préface de Caroline Wartel</a> et se ferme sur <a href="{rel}le-livre.html#envoi">neuf vers d’Isabelle Jespersen</a>.</p>
</section>

<section class="v2-bloc">
  <h2>Les chansons</h2>
  <p class="v2-chapo">Ces chansons forment un même album, « Marcher sur un fil », né du recueil, à écouter d’une traite <a href="{ALBUM_YT}" rel="noopener">sur YouTube</a>. Les paroles sont mes poèmes, mot pour mot. La musique et la voix ont été produites avec un outil d’intelligence artificielle, sur mes consignes : ce sont des maquettes, en attendant de vrais artistes.</p>
  <div class="v2-chansons">{chansons}</div>
  <p class="v2-entrees">Par l’auteur : {enregs}. Pour ne pas manquer la suivante : <a href="{CHAINE_YT}?sub_confirmation=1" rel="noopener">s’abonner à la chaîne YouTube</a>.</p>
</section>

{AVIS}
<section class="v2-duo">
  <div class="v2-bloc"><h2>Soutenir</h2><p>Ce site est gratuit. Si un poème vous a plu, un don d’un euro me va très bien ; à partir de vingt euros, je vous envoie le livre imprimé et dédicacé dès qu’il existe sur papier. Et le plus simple : envoyez un poème à ceux qui pourraient l’aimer.</p>
    <p class="v2-boutons"><a class="v2-btn plein" href="{TIPEEE}" rel="noopener">Soutenir sur Tipeee</a> <a class="v2-btn" href="{rel}soutenir.html">Toutes les façons d’aider</a></p></div>
  <div class="v2-bloc"><h2>Collaborer</h2><p>Pour le recueil, un éditeur est intéressé, et même volontaire : cela reste à concrétiser. Je cherche aussi des musiciens et des voix pour les chansons, des illustrateurs, des vidéastes. Les textes et les chansons sont tous droits réservés : écrivez-moi d’abord, on en parle.</p>
    <p class="v2-boutons"><a class="v2-btn plein" href="{rel}contact.html">Me contacter</a></p></div>
</section>
{partage_html(SITE, "Marcher sur un fil, les poèmes de Delideal", "Partager", "Si ces poèmes vous plaisent, faites-les circuler.")}
</div>
<script>document.querySelectorAll("[data-vote]").forEach(function(b){{b.addEventListener("click",function(){{document.querySelectorAll("[data-vote]").forEach(function(x){{x.classList.remove("plein");x.textContent="Je préfère celle-ci";}});b.classList.add("plein");b.textContent="Votre choix";var m=document.getElementById("v2-merci");if(m)m.hidden=false;}});}});</script>
"""

def album_html():
    """L'album et comment l'écouter : page courte, à l'adresse delideal.art/album, celle que l'on donne sur les réseaux, dans les PDF et le Kindle."""
    n_ch = NOMBRES_MIN.get(len(MAQUETTES), str(len(MAQUETTES)))
    # la première chanson en tête de gondole : un bandeau sur toute la largeur (img/<slug>-bandeau.jpg, 960 × 480), quand les autres remplissent des rangées de trois
    def tuile(i, mq):
        alt = f'« {esc(mq["title"])} », chanson de l’album Marcher sur un fil'
        if i == 0 and (len(MAQUETTES) - 1) % 3 == 0 and (ROOT / "img" / f'{mq["slug"]}-bandeau.jpg').exists():
            return f'<img class="tete" src="img/{mq["slug"]}-bandeau.jpg?v={VERSION}" alt="{alt}" width="960" height="480">'
        return f'<img src="img/{mq["slug"]}.jpg?v={VERSION}" alt="{alt}" width="480" height="480">'
    mosaique = "".join(tuile(i, mq) for i, mq in enumerate(MAQUETTES))
    pistes = "".join(
        f'<li><span class="album-piste"><strong>{esc(mq["title"])}</strong> <span class="etiquette">{esc(GENRES.get(mq["slug"], "chanson"))}</span></span>'
        f'<span class="album-liens"><a href="{mq["yt"]}" rel="noopener">écouter</a> · <a href="musique.html#chanson-{mq["slug"]}">le texte</a></span></li>'
        for mq in MAQUETTES)
    return f"""
<div class="v2">
<section class="v2-hero">
  <div class="v2-hero-texte">
    <p class="v2-surtitre">Delideal · l’album</p>
    <h1>Marcher sur un fil</h1>
    <div class="fil" aria-hidden="true"></div>
    <p class="v2-sous-titre">{n_ch} chansons nées de mes poèmes</p>
    <p class="v2-accroche">L’album s’écoute d’une traite sur YouTube : {n_ch.lower()} clips, à la suite. Les paroles sont mes poèmes, mot pour mot.</p>
    <p class="v2-boutons"><a class="v2-btn plein" href="{ALBUM_YT}" rel="noopener" data-goatcounter-click="album-youtube">Écouter l’album sur YouTube</a></p>
  </div>
  <a class="album-mosaique" href="{ALBUM_YT}" rel="noopener" aria-label="Écouter l’album sur YouTube">{mosaique}</a>
</section>

<section class="v2-bloc">
  <h2>Chanson par chanson</h2>
  <p class="v2-chapo">Dans l’ordre de l’album. Chaque chanson a son clip sur YouTube et son texte complet sur ce site.</p>
  <ol class="album-pistes">{pistes}</ol>
  <p class="v2-entrees">Pour ne pas manquer la suivante : <a href="{CHAINE_YT}?sub_confirmation=1" rel="noopener">s’abonner à la chaîne YouTube</a>.</p>
</section>

<section class="v2-duo">
  <div class="v2-bloc"><h2>Sur les plateformes</h2><p>Cinq chansons sont déjà en vente et en écoute, sous le nom Delideal, sur {PLATEFORMES}.</p></div>
  <div class="v2-bloc"><h2>Des maquettes</h2><p>La musique et la voix ont été produites avec un outil d’intelligence artificielle, sur mes consignes : ce sont des maquettes, en attendant de vrais artistes. Si l’un de ces textes vous parle, <a href="contact.html">écrivez-moi</a>.</p></div>
</section>

<section class="v2-bloc">
  <h2>Les poèmes</h2>
  <p class="v2-chapo">Ces chansons sont nées du recueil du même nom : {len(ALL)} poèmes, à lire sur ce site.</p>
  <p class="v2-boutons"><a class="v2-btn plein" href="poemes.html">Lire les poèmes</a> <a class="v2-btn" href="le-livre.html">Le livre</a></p>
</section>
{partage_html(SITE + "/album", "Marcher sur un fil, l’album de Delideal", "Partager l’album")}
</div>
"""

N_CH_MIN = NOMBRES_MIN.get(len(MAQUETTES), str(len(MAQUETTES))).lower()   # « dix », en toutes lettres
PAGES = {
"index.html": dict(
  title="Delideal : poèmes et chansons, Marcher sur un fil",
  description=f"Marcher sur un fil : les poèmes de Delideal à lire en ligne, l’album de {N_CH_MIN} chansons qui en est né (chanson, trip-hop, rock, rap, punk), le livre en PDF et sur Kindle.",
  body=accueil_v2("", avis=True)),
"album.html": dict(
  title=f"Marcher sur un fil, l’album de Delideal : {N_CH_MIN} chansons à écouter",
  description=f"Marcher sur un fil, l’album de Delideal : {N_CH_MIN} chansons dont les paroles sont ses poèmes, mot pour mot. À écouter sur YouTube ou chanson par chanson.",
  ogtype="music.album",
  body=album_html()),
"musique.html": dict(
  title="Chansons de Delideal : poèmes mis en musique, paroles complètes",
  description=f"Les {N_CH_MIN} chansons nées des poèmes de Delideal (chanson, trip-hop, rock, rap, punk, musique du monde), à écouter ici ou sur YouTube, avec leurs paroles complètes.",
  body=f"""
<h1 class="titre-fil">Musique</h1>
<div class="fil" aria-hidden="true"></div>
<p class="intro-site">Les chansons nées de <em>Marcher sur un fil</em>, avec leurs textes complets et les liens pour les écouter.</p>
{musique_blocs()}
"""),
"contact.html": dict(
  title="Contact — Delideal",
  description="Écrire à Delideal : lecteurs, éditeurs, musiciens, chanteurs, illustrateurs, vidéastes. Collaborations et droits.",
  body=f"""
<h1 class="titre-fil">Contact</h1>
<div class="fil" aria-hidden="true"></div>
<p>Pour m’écrire : <a class="courriel" data-u="sebastien.nadler" data-d="gmail.com" href="#">sebastien.nadler [at] gmail.com</a>.</p>
<p>Je lis tout et je réponds : lecteurs, éditeurs, musiciens, chanteurs, illustrateurs, vidéastes, journalistes.</p>
<p>On me trouve aussi sur <a href="{INSTAGRAM}" rel="noopener">Instagram</a>, sur <a href="{FACEBOOK}" rel="noopener">Facebook</a> et sur <a href="{CHAINE_YT}" rel="noopener">YouTube</a>.</p>
<h2>Collaborations</h2>
<p>Pour le recueil, un éditeur est intéressé, et même volontaire : cela reste à concrétiser. Je cherche aussi des collaborations : des musiciennes et des musiciens, des chanteuses et des chanteurs pour jouer et chanter ces textes, des illustrateurs, des vidéastes. Si un texte ou une chanson vous parle, écrivez-moi : on en discute, sans engagement de part et d’autre.</p>
<h2>Droits</h2>
<p>Tous droits réservés. Les poèmes, les paroles, les chansons et les enregistrements de ce site ne peuvent pas être reproduits, diffusés, adaptés, mis en musique ou utilisés commercialement sans mon accord écrit. Cela vaut pour tout : ce que j’ai joué et chanté moi-même comme les maquettes produites avec un outil d’intelligence artificielle, puisque leurs paroles sont mes poèmes, mot pour mot.</p>
<p>Chercher des collaborations ne veut pas dire que tout est libre : demandez-moi d’abord. Partager le lien d’une page ou d’une chanson, en revanche, est toujours bienvenu.</p>
"""),
"soutenir.html": dict(
  title="Soutenir — Delideal",
  description="Soutenir le travail de Delideal : contributions, éditeurs, musiciens, illustrateurs, vidéastes.",
  body=f"""
<h1 class="titre-fil">Soutenir</h1>
<div class="fil" aria-hidden="true"></div>
<p>Écrire, publier, mettre en musique : tout cela prend du temps et un peu d’argent — le site et son nom de domaine, le matériel pour enregistrer, les heures. Ce site est gratuit. Le premier but est simple : rentrer dans mes frais. Voici cinq façons d’aider.</p>
<h2>Contribuer</h2>
<p>Un don, ponctuel ou mensuel, sur Tipeee, plateforme française dédiée aux créateurs. Il sert à faire vivre ce site, à continuer d’écrire, et à réunir les moyens de publier le recueil <em>Marcher sur un fil</em> en vrai livre.</p>
<p><a class="bouton" href="{TIPEEE}" rel="noopener">Soutenir Delideal sur Tipeee</a></p>
<p>{LIVRE_NUM_LISEUSE} Mais si vous l’avez lu ici et qu’un seul poème vous a plu, un don d’un euro — le prix d’un café — me va très bien : sur Tipeee, il m’arrive presque entier. À partir de vingt euros, je m’engage à envoyer le livre imprimé et dédicacé aux cinquante premières personnes, dès qu’il existe sur papier — ce qui peut prendre plusieurs mois ; au-delà, je ferai ce que je peux.</p>
<h2>Faire boule de neige</h2>
<p>Ce recueil circulera d’abord si vous le faites circuler. Si un texte vous a touché, envoyez-le à ceux qui pourraient l’aimer, en leur disant pourquoi. Partagez une chanson. {AVIS_AMAZON} Parlez-en à un libraire, à un éditeur, à un musicien. Un poème qui passe de main en main, c’est déjà une édition.</p>
<h2>Éditer</h2>
<p>Pour le recueil, un éditeur est intéressé, et même volontaire : cela reste à concrétiser. Le manuscrit est prêt et se lit en entier sur ce site. <a href="contact.html">Écrivez-moi</a>.</p>
<h2>Mettre en musique</h2>
<p>Plusieurs poèmes sont déjà des chansons, d’autres n’existent qu’en maquette : la page <a href="musique.html">Musique</a> montre la direction. Si vous êtes musicienne ou musicien et qu’un texte vous parle, <a href="contact.html">écrivez-moi</a>.</p>
<h2>Faire connaître</h2>
<p>Le plus simple, et ce qui compte le plus : faire lire. Si ces poèmes vous plaisent, diffusez-les largement.</p>
{partage_html(SITE, "Marcher sur un fil, les poèmes de Delideal", "Partager", "Partagez-les autour de vous, aussi loin que vous voulez.")}
<h2>Illustrer, filmer</h2>
<p>Ce site a peu d’images. Le livre, lui, pourrait en avoir : dessin, peinture, gravure, photographie. Et les chansons mériteraient des clips. Si vous illustrez, si vous filmez ou montez des images, et qu’un texte ou une musique vous inspire, <a href="contact.html">écrivez-moi</a> : on en parle, sans engagement de part et d’autre.</p>
"""),
"404.html": dict(
  title="Page introuvable — Delideal", robots="noindex,nofollow",
  description="Cette page n’existe pas ou plus.",
  body="""
<h1 class="titre-fil">Page introuvable</h1>
<div class="fil" aria-hidden="true"></div>
<p>Cette page n’existe pas, ou n’existe plus : quelques textes ont changé de place quand le recueil a retrouvé sa forme.</p>
<p>Pour retrouver votre chemin : <a href="/">l’accueil</a>, <a href="/poemes.html">le sommaire des poèmes</a>, <a href="/le-livre.html">le livre</a>, <a href="/musique.html">la musique</a>.</p>
"""),
"mentions-legales.html": dict(
  title="Mentions légales — Delideal", robots="noindex,follow",
  description="Mentions légales du site delideal.art.",
  body="""
<h1 class="titre-fil">Mentions légales</h1>
<div class="fil" aria-hidden="true"></div>
<h2>Éditeur</h2>
<p>Ce site est édité à titre non professionnel par son auteur, qui publie sous le nom de Delideal ; comme la loi le permet pour un éditeur non professionnel, son identité est connue de l’hébergeur. Contact : <a class="courriel" data-u="sebastien.nadler" data-d="gmail.com" href="#">sebastien.nadler [at] gmail.com</a>.</p>
<h2>Hébergement</h2>
<p>GitHub Pages — GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>
<h2>Propriété intellectuelle</h2>
<p>Tous les textes et musiques sont l’œuvre de leur auteur et protégés par le droit d’auteur. Toute reproduction sans accord écrit est interdite, à l’exception de la citation courte avec mention de la source.</p>
<h2>Données personnelles</h2>
<p>Ce site ne dépose aucun cookie. Les polices, les musiques et les images sont servies par le site lui-même. La seule ressource extérieure est un compteur de fréquentation, <a href="https://www.goatcounter.com/" rel="noopener">GoatCounter</a>, qui compte les pages vues sans cookie ni identifiant, sans suivre les visiteurs d’un site à l’autre et sans conserver d’adresse IP : il n’y a donc pas de bandeau de consentement à afficher. Le choix du thème clair ou sombre est mémorisé dans votre navigateur uniquement. Les liens vers YouTube, Tipeee, Amazon ou les réseaux sociaux mènent vers ces services, qui appliquent leurs propres règles.</p>
"""),
}

def build():
    written = []
    for name, p in PAGES.items():
        (ROOT / name).write_text(page(name, p["title"], p["description"], p["body"], robots=p.get("robots", "index,follow"), ogtype=p.get("ogtype", "website")), encoding="utf-8")
        written.append(name)
    (ROOT / "apercu").mkdir(exist_ok=True)   # maquette du nouvel accueil : non référencée, hors sitemap
    (ROOT / "apercu" / "index.html").write_text('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=../"><link rel="canonical" href="' + SITE + '/"><title>Delideal</title></head><body><p><a href="../">Aller à l’accueil</a></p></body></html>', encoding="utf-8")
    (ROOT / "poemes.html").write_text(sommaire_page(), encoding="utf-8"); written.append("poemes.html")
    (ROOT / "le-livre.html").write_text(livre_page(), encoding="utf-8"); written.append("le-livre.html")
    (ROOT / "credits.html").write_text(credits_page(), encoding="utf-8"); written.append("credits.html")
    (ROOT / "poemes").mkdir(exist_ok=True)
    for i, (P, e) in enumerate(ALL):
        (ROOT / "poemes" / f'{e["slug"]}.html').write_text(poem_page(i), encoding="utf-8")
    # pages orphelines (textes retirés) : supprimées si possible, sinon signalées
    keep = {f'{e["slug"]}.html' for _, e in ALL}
    for f in (ROOT / "poemes").glob("*.html"):
        if f.name not in keep:
            try:
                f.unlink(); print("page retirée :", f.name)
            except OSError:
                print("page orpheline à déplacer à la main :", f.name)
    urls = [SITE + "/" + ("" if n == "index.html" else n) for n in written if PAGES.get(n, {}).get("robots", "index").startswith("index")]
    urls += [f'{SITE}/poemes/{e["slug"]}.html' for _, e in ALL]
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{u}</loc><lastmod>{date.today().isoformat()}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8")
    print(f"Pages générées : {len(written)} pages fixes + {len(ALL)} poèmes + sitemap.xml")

if __name__ == "__main__":
    build()
