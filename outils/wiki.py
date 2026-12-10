#!/usr/bin/env python3
"""Outil du wiki communautaire switch.zap-info.com (aucune dépendance).

  python3 outils/wiki.py verifier fiches/          vérifie toutes les fiches (à lancer avant une proposition)
  python3 outils/wiki.py assembler fiches/ sortie.md   produit le fichier source lu par le générateur du site
  python3 outils/wiki.py eclater fiches.md fiches/     découpe un fichier source en une fiche par fichier

Format d'une fiche : voir CONTRIBUTING.md.
"""
import json, pathlib, re, sys

RUBRIQUES = ["Comprendre", "Installer et entretenir", "Utiliser", "Dépannage", "Matériel"]
CHAMPS = ["titre", "court", "rubrique", "desc", "seo", "source", "ordre"]
OBLIGATOIRES = ["titre", "court", "rubrique", "desc", "seo", "ordre"]
TAG = "switch098-21"
ALERTES = {"!!": "WARNING", "i>": "NOTE"}
INTERDITS = [  # contenus refusés : obtention de jeux, boutiques de titres
    r"\btinfoil\b", r"\bnsz\b", r"\bnxbrew\b", r"\bnsw2u\b", r"\bdbi\b.*\bshop\b", r"\bshop\b.*\b(nsp|xci)\b",
    r"t[ée]l[ée]charg\w* (des |les |de )?(jeux|roms?|nsp|xci)", r"\broms? (gratuite?s?|à télécharger)",
    r"\bhbg ?shop\b", r"\bfree ?shop\b",
]
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF]")


def lire_fiche(p):
    s = p.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", s, re.S)
    if not m:
        raise ValueError("en-tête --- … --- absent ou mal fermé")
    meta = {}
    for l in m.group(1).split("\n"):
        if not l.strip():
            continue
        k, _, v = l.partition(":")
        k, v = k.strip(), v.strip()
        if k not in CHAMPS:
            raise ValueError(f"champ inconnu « {k} »")
        meta[k] = json.loads(v) if v.startswith('"') else v
    return meta, m.group(2).strip()


def corps_vers_source(body):
    """Alertes GitHub (> [!WARNING] / > [!NOTE]) -> marqueurs du générateur (!! / i>)."""
    inv = {v: k for k, v in ALERTES.items()}
    out, lignes, i = [], body.split("\n"), 0
    while i < len(lignes):
        m = re.match(r"^> \[!(WARNING|NOTE)\]\s*$", lignes[i])
        if m:
            txt, i = [], i + 1
            while i < len(lignes) and lignes[i].startswith(">"):
                txt.append(lignes[i][1:].strip()); i += 1
            out.append(inv[m.group(1)] + " " + " ".join(t for t in txt if t))
        else:
            out.append(lignes[i]); i += 1
    return "\n".join(out)


def source_vers_corps(body):
    out = []
    for l in body.split("\n"):
        m = re.match(r"^(!!|i>) (.*)$", l)
        out.append(f"> [!{ALERTES[m.group(1)]}]\n> {m.group(2)}" if m else l)
    return "\n".join(out)


def fiches(d):
    return sorted(pathlib.Path(d).glob("*.md"))


def verifier(d):
    erreurs, vus, slugs = [], {}, {p.stem for p in fiches(d)}
    for p in fiches(d):
        e = lambda msg: erreurs.append(f"{p.name} : {msg}")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", p.stem):
            e("nom de fichier : minuscules, chiffres et tirets seulement")
        try:
            meta, body = lire_fiche(p)
        except Exception as x:
            e(str(x)); continue
        for k in OBLIGATOIRES:
            if not str(meta.get(k, "")).strip():
                e(f"champ « {k} » manquant")
        if meta.get("rubrique") and meta["rubrique"] not in RUBRIQUES:
            e(f"rubrique « {meta['rubrique']} » inconnue (choix : {', '.join(RUBRIQUES)})")
        if meta.get("ordre") and not str(meta["ordre"]).isdigit():
            e("ordre : un nombre entier")
        if not 70 <= len(meta.get("desc", "")) <= 165:
            e(f"desc : {len(meta.get('desc', ''))} caractères (entre 70 et 165)")
        if not 25 <= len(meta.get("seo", "")) <= 65:
            e(f"seo : {len(meta.get('seo', ''))} caractères (entre 25 et 65)")
        if len(meta.get("court", "")) > 40:
            e("court : 40 caractères au plus")
        for k in ("titre", "court", "seo"):
            if meta.get(k) in vus.get(k, {}):
                e(f"{k} identique à {vus[k][meta[k]]}")
            vus.setdefault(k, {})[meta.get(k)] = p.name
        if re.search(r"^# ", body, re.M):
            e("pas de titre « # » dans le corps : le titre vient du champ « titre »")
        sans_code = re.sub(r"```.*?```", "", body, flags=re.S)
        sans_code = re.sub(r"`[^`\n]*`", "", sans_code)
        if re.search(r"<\s*/?\s*[a-zA-Z][^>]*>", sans_code):
            e("HTML brut interdit : utilisez le Markdown")
        if re.search(r"\]\(\s*(javascript|data|vbscript):", body, re.I):
            e("lien javascript:/data: interdit")
        if EMOJI.search(body + json.dumps(meta, ensure_ascii=False)):
            e("pas d'emoji")
        for r in INTERDITS:
            m = re.search(r, sans_code, re.I)
            if m:
                e(f"contenu refusé (obtention de jeux / boutique de titres) : « {m.group(0)} »")
        for l in body.split("\n"):
            liens = re.findall(r"https?://[^\s)\]]+", l)
            for u in liens:
                if re.search(r"amazon\.|amzn\.|aliexpress|s\.click|awin|tradedoubler|[?&](tag|aff|ref)=", u, re.I):
                    if not l.startswith("a> "):
                        e(f"lien commercial hors encadré « a> » : {u} (les encadrés affiliés sont gérés par l'éditeur)")
                    elif "amazon." not in u or f"tag={TAG}" not in u:
                        e(f"lien affilié non conforme : {u}")
        for l in re.findall(r"\]\(([a-z0-9-]+)\.html", body):
            if l not in slugs:
                e(f"lien vers une fiche inexistante : {l}.html")
        for m in re.finditer(r"^> \[!([A-Z]+)\]", body, re.M):
            if m.group(1) not in ("WARNING", "NOTE"):
                e(f"alerte [!{m.group(1)}] non gérée : [!WARNING] ou [!NOTE] seulement")
    for x in erreurs:
        print("ERREUR", x)
    print(f"{len(fiches(d))} fiches, {len(erreurs)} erreur(s)")
    return not erreurs


def assembler(d, sortie):
    lst = []
    for p in fiches(d):
        meta, body = lire_fiche(p)
        lst.append((int(meta["ordre"]), p.stem, meta, body))
    out = []
    for _, slug, meta, body in sorted(lst):
        tete = "".join(f"{k}: {meta[k]}\n" for k in CHAMPS if k != "ordre" and k in meta)
        out.append(f"=== {slug}\n{tete}---\n{corps_vers_source(body)}\n\n")
    pathlib.Path(sortie).write_text("".join(out), encoding="utf-8")
    print(len(lst), "fiches assemblées dans", sortie)


def eclater(src, d):
    d = pathlib.Path(d); d.mkdir(parents=True, exist_ok=True)
    blocs = re.split(r"^=== ", pathlib.Path(src).read_text(encoding="utf-8"), flags=re.M)[1:]
    for n, b in enumerate(blocs, 1):
        slug, rest = b.split("\n", 1)
        meta_txt, body = rest.split("\n---\n", 1)
        meta = dict(l.split(": ", 1) for l in meta_txt.strip().split("\n"))
        meta["ordre"] = str(n * 10)
        tete = "".join(f"{k}: {json.dumps(meta[k], ensure_ascii=False) if k != 'ordre' else meta[k]}\n" for k in CHAMPS if k in meta)
        (d / f"{slug.strip()}.md").write_text(f"---\n{tete}---\n\n{source_vers_corps(body.strip())}\n", encoding="utf-8")
    print(len(blocs), "fiches écrites dans", d)


if __name__ == "__main__":
    cmd, *a = sys.argv[1:] or ["aide"]
    if cmd == "verifier":
        sys.exit(0 if verifier(a[0] if a else "fiches") else 1)
    elif cmd == "assembler":
        assembler(*a)
    elif cmd == "eclater":
        eclater(*a)
    else:
        print(__doc__)
