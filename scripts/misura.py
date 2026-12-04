#!/usr/bin/env python3
"""Fase 0 del collegio editoriale: misura il manoscritto prima di leggerlo.

Uso: python3 misura.py MANOSCRITTO [--json] [--blocchi N]
Formati: .md, .txt, .docx. Il testo dopo un titolo "Appunti" (qualunque livello) è escluso.
Capitoli riconosciuti, nell'ordine: "## I." (romani), "Capitolo N" / "CAPITOLO N", titoli markdown "#"/"##".
"""
import io, json, re, sys, zipfile


def leggi(path):
    if path.lower().endswith(".docx"):
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml").decode("utf-8")
        paragrafi = []
        for p in re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S):
            testo = "".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", p))
            stile = re.search(r'<w:pStyle w:val="([^"]+)"', p)
            if stile and re.match(r"(Heading|Titolo)\s*[12]$", stile.group(1), re.I) and testo.strip():
                testo = "## " + testo.strip()
            paragrafi.append(testo)
        return "\n".join(paragrafi)
    return io.open(path, encoding="utf-8").read()


MODELLI = [
    ("romani", r"^#{1,3}\s*([IVXLC]+)\.?\s*$"),
    ("capitolo", r"^(?:#{1,3}\s*)?(?:capitolo|CAPITOLO|Capitolo)\s+(\w+).*$"),
    ("titoli", r"^#{1,2}\s+(.+?)\s*$"),
]


def capitoli(corpo):
    for nome, rx in MODELLI:
        parti = re.split(rx, corpo, flags=re.M)
        if len(parti) >= 5:  # almeno due capitoli
            return nome, [(parti[i].strip(), parti[i + 1]) for i in range(1, len(parti), 2)]
    return "nessuno", [("tutto", corpo)]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    blocchi = 5
    if "--blocchi" in sys.argv:
        blocchi = int(sys.argv[sys.argv.index("--blocchi") + 1])
        args = [a for a in args if a != str(blocchi)]
    t = leggi(args[0])
    corpo = re.split(r"^#{1,6}\s*Appunti.*$", t, flags=re.M | re.I)[0]
    modo, cap = capitoli(corpo)
    frasi = [f for f in re.split(r"[.!?…]+", corpo) if f.strip()]
    m = {
        "file": args[0],
        "parole": len(corpo.split()),
        "caratteri": len(corpo),
        "token_stimati": int(len(corpo) / 3.7),
        "capitoli": len(cap),
        "riconoscimento_capitoli": modo,
        "grassetto": len(re.findall(r"\*\*[^*]+\*\*", corpo)),
        "lineette_lunghe": corpo.count("—"),
        "lunghezza_media_frase": round(sum(len(f.split()) for f in frasi) / max(len(frasi), 1), 1),
        "virgole_per_punto": round(corpo.count(",") / max(corpo.count("."), 1), 2),
        "capitoli_per_lunghezza": [
            {"capitolo": c, "parole": len(b.split())}
            for c, b in sorted(cap, key=lambda x: -len(x[1].split()))[:6]
        ],
        # Blocchi per l'editor di linea: N capitoli ciascuno, in ordine.
        "blocchi_editor_linea": [
            [c for c, _ in cap[i:i + blocchi]] for i in range(0, len(cap), blocchi)
        ],
    }
    if "--json" in sys.argv:
        print(json.dumps(m, ensure_ascii=False, indent=2))
        return
    print("parole: %(parole)d · caratteri: %(caratteri)d · token stimati: ~%(token_stimati)d" % m)
    print("capitoli: %(capitoli)d (riconosciuti come: %(riconoscimento_capitoli)s)" % m)
    print("grassetto: %(grassetto)d · lineette lunghe: %(lineette_lunghe)d" % m)
    print("lunghezza media frase: %(lunghezza_media_frase).1f parole · virgole per punto: %(virgole_per_punto).2f" % m)
    print("\ncapitoli più lunghi:")
    for c in m["capitoli_per_lunghezza"]:
        print("  %-30s %6d parole" % (c["capitolo"][:30], c["parole"]))
    print("\nblocchi per l'editor di linea:")
    for i, b in enumerate(m["blocchi_editor_linea"], 1):
        print("  %d. %s → %s" % (i, b[0][:25], b[-1][:25]))
    if modo == "nessuno":
        print("\n! Nessun capitolo riconosciuto: chiedi all'autore come sono marcati.")


if __name__ == "__main__":
    main()
