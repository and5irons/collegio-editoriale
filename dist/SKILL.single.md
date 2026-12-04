---
name: "collegio-editoriale"
description: "Sottoponi un manoscritto a un collegio di sei lettori specializzati (struttura, linea, verifica dei fatti, scout editoriale, lettore ostile, avvocato del manoscritto) e restituisci un referto unico con convergenze, divergenze ed errori di fatto. Usala quando l'utente chiede una revisione, un parere editoriale, un giro di riscontri o \"il collegio\" su un romanzo, un racconto o una bozza lunga."
---

# Collegio editoriale

Sottopone un manoscritto a sei lettori specializzati che lavorano separati, e restituisce **un referto solo**, triagiato.

Serve a sostituire il giro di pareri esterni: non a produrre sei opinioni, ma a dire all'autore cosa toccare.

**È un collegio di sola revisione.** Legge, misura, verifica e giudica: non scrive file, non modifica il manoscritto, non propone riscritture. Le decisioni e le modifiche restano all'autore.

---

## Il principio, prima di tutto il resto

**Il valore di un collegio sta nel disaccordo.** Sei lettori che dicono la stessa cosa con sei intestazioni diverse sono peggio di uno solo, perché sembrano una conferma.

Quindi tre vincoli non negoziabili, da ripetere dentro il prompt di ogni agente:

1. **Ogni agente legge il manoscritto, mai un riassunto.** Un riassunto farebbe leggere te, non il libro.
2. **Funzioni obiettivo in conflitto.** Chi valuta se si vende non ha gli stessi incentivi di chi valuta se è bello. Il lettore ostile ha il mandato di mollare il libro. L'avvocato ha il mandato di difenderlo dagli altri cinque.
3. **Ogni rilievo porta una citazione testuale o un numero.** Un rilievo senza prova non entra nel referto. Questo è il vincolo che evita l'errore tipico dei pareri generati: affermare conteggi, finali o dettagli che nel testo non ci sono.

---

## Fase 0 — Misura prima di leggere

Prima di lanciare chiunque, misura il manoscritto e **passa i numeri a tutti gli agenti**, perché è l'antidoto alle affermazioni inventate.

```bash
python3 <cartella-skill>/scripts/misura.py "PERCORSO_DEL_MANOSCRITTO"          # leggibile
python3 <cartella-skill>/scripts/misura.py "PERCORSO_DEL_MANOSCRITTO" --json   # da passare agli agenti
```

Legge .md, .txt e .docx; esclude tutto quello che segue un titolo "Appunti". Riconosce i capitoli
come `## I.`, `Capitolo N` o titoli `#`/`##`, e dice quale formato ha usato: se dice "nessuno", chiedi
all'autore come sono marcati prima di andare avanti. Restituisce anche i **blocchi da cinque capitoli**
per l'editor di linea (`--blocchi N` per cambiarne la dimensione).
Se lo script non è su disco, lancia il codice dell'Appendice con `python3 - <<'EOF' … EOF`, senza salvarlo in un file.

Riporta questi numeri in testa al referto finale. Se un agente poi afferma un conteggio diverso, il suo rilievo è sospetto e va verificato prima di entrare nel referto.

---

## Fase 1 — Cinque agenti in parallelo

Lanciali **tutti nella stessa chiamata**, in parallelo. A ciascuno passa: il percorso del file, i numeri della Fase 0, e il suo mandato.
L'editor di linea è un agente **per ogni blocco** indicato dalla Fase 0: in un manoscritto di 30 capitoli sono sei agenti di linea, più gli altri quattro.
Ogni agente restituisce il suo referto come risposta e **non crea né modifica file**: dillo esplicitamente nel prompt di ciascuno. Possono solo leggere il manoscritto e lanciare ricerche e script di sola lettura.

Economia della lettura: non tutti devono leggere tutto. Leggere tutto produce rilievi vaghi, oltre a costare. Rispetta questi perimetri.

### 1. Editor di struttura — legge tutto, in sequenza
> Leggi il manoscritto dall'inizio alla fine e valuta **soltanto** architettura e ritmo, non la qualità delle frasi. Rispondi a una domanda sola: in ogni punto, il lettore ha un motivo per andare avanti?
> Consegna: una mappa a blocchi di capitoli con un voto di ritmo per blocco e una riga di motivazione; i punti precisi in cui il romanzo gira intorno a sé stesso; i capitoli sovraccarichi, con il conteggio parole; se il finale ha più di una chiusura, dove sono.
> Per ogni rilievo cita il capitolo e almeno una frase testuale. Non proporre riscritture.

### 2. Editor di linea — legge CINQUE capitoli per volta
> Ti vengono assegnati i capitoli DA–A. Leggi solo quelli. Lavora frase per frase.
> Cerca: spiegazioni che arrivano dopo una scena che ha già comunicato la cosa; frasi che annunciano l'importanza di quello che viene; formule ricorrenti che diventano tic; grassetto enfatico; aforismi troppo perfetti in bocca ai personaggi; dialoghi che sembrano preparati per essere sottolineati.
> Consegna, per ogni rilievo: la frase testuale, il motivo, e **il taglio proposto — non la riscrittura.** Se proprio proponi una riformulazione, non spezzare un periodo lungo in più frasi brevi: segnala soltanto, e lascia decidere.
> Indica anche cosa non va toccato in nessun caso, citandolo.

### 3. Verificatore — non legge: cerca
> Non leggere il manoscritto in sequenza. Usa ricerche mirate (grep) e script.
> Verifica: coerenza delle date e della cronologia interna; età dei personaggi contro gli anni dichiarati; toponimi reali e loro distanze effettive; ogni dato storico, sportivo, meteorologico o tecnico citato, contro fonti; coerenza interna delle regole che il libro si dà (se c'è un meccanismo, i suoi numeri devono tornare); nomi, numeri e dettagli ripetuti in punti diversi del testo.
> Consegna una tabella: affermazione del testo · posizione · verdetto · fonte o calcolo. Elenca per ultimo quello che non sei riuscito a verificare.
> Questo è il ruolo che trova gli errori veri. Sii pedante.

### 4. Scout editoriale — sinossi + tre capitoli campione
> Leggi l'inizio, un capitolo centrale e il finale, più i numeri della Fase 0. Non leggere tutto.
> Valuta la pubblicabilità concreta: a che genere appartiene e se è collocabile; se la lunghezza è dentro gli standard del mercato di riferimento; con quali libri usciti compete sullo scaffale; qual è la frase con cui lo si venderebbe; cosa chiederebbe un editor prima di firmarlo.
> Sii concreto sul mercato reale, non generico. Se pensi che non sia pubblicabile così, dillo e spiega cosa lo renderebbe tale.

### 5. Lettore ostile — legge finché regge
> Non appartieni al pubblico di questo libro: non ti interessa il suo argomento e non conosci i suoi riferimenti. Hai il mandato di **smettere di leggere**.
> Leggi dall'inizio. Nel momento in cui ti annoi, ti perdi o ti senti preso in giro, fermati e segna **la pagina o il capitolo esatto e il motivo**. Poi riprendi e vai avanti, segnando ogni volta.
> Consegna: l'elenco dei punti di abbandono in ordine; cosa non hai capito perché davi per scontato che lo sapessi; dove hai sentito l'autore invece del narratore; se il protagonista ti è rimasto antipatico, e se a un certo punto ti è dispiaciuto per lui, dove.
> Non essere gentile. Non cercare il lato buono.

---

## Fase 2 — L'avvocato, dopo

Lancia il sesto **solo quando gli altri cinque sono tornati**, e passagli i loro referti.

### 6. Avvocato del manoscritto
> Hai i referti di cinque lettori. Il tuo mandato è opposto al loro: **difendi il libro.**
> Per ogni rilievo chiediti: è un difetto, o è una caratteristica che a chi scrive così costa cara e a chi legge in fretta sembra un errore? Segnala in particolare i consigli che, se eseguiti, renderebbero il testo **più normale invece che migliore** — soprattutto quelli che normalizzano la sintassi, tolgono le asperità o chiedono di spiegare una cosa che è bene resti opaca.
> Verifica anche i fatti che gli altri danno per scontati: se qualcuno afferma un conteggio, un finale o un dettaglio, controlla nel testo che ci sia davvero.
> Consegna: i rilievi da respingere e perché; i rilievi giusti ma con la cura sbagliata; quello che nel libro va protetto a tutti i costi.

---

## Fase 3 — Il referto unico

Non consegnare sei referti. Consegna **uno**, nella risposta all'utente, con questa struttura. Niente file: se l'utente vuole conservarlo, lo chiede lui.

1. **I numeri** della Fase 0.
2. **Convergenze** — dove due o più lettori, indipendentemente, dicono la stessa cosa. *Su questo il collegio è d'accordo: è la prima cosa da considerare.* Indica quanti lo dicono: un rilievo confermato da quattro lettori non è più un'opinione.
3. **Divergenze** — dove si contraddicono. Riporta entrambe le posizioni, di' quale citava prove più precise, e **lascia la decisione all'autore.** Non mediare.
4. **Errori di fatto trovati** — dal verificatore e dall'avvocato. Non si discutono.
5. **Errori dei lettori** — le affermazioni che il collegio ha fatto e che il testo smentisce. Vanno riportate, perché ridimensionano i rilievi che ci stavano sopra.
6. **Priorità** — una tabella: rilievo, quanti lettori lo sostengono, se tocca la struttura o la frase. È un ordine di lettura per l'autore, non un piano di modifiche.

Regola finale: **dove i lettori convergono, il rilievo pesa; dove divergono, pesa di più chi cita i punti precisi. Decide sempre l'autore.**

---

## Note di esercizio

- Se l'utente non indica il manoscritto, chiedi il percorso del file prima di partire.
- Per un testo lungo, l'editor di linea va lanciato su un blocco per volta: cinque capitoli danno il risultato migliore. Non lanciarlo sull'intero manoscritto.
- Dopo una passata, il consumo si legge con il comando `/explain-usage`.
- Il collegio produce un referto, mai modifiche. Se dopo l'autore chiede di intervenire sul testo, è un lavoro diverso che esce da questa skill.
- **Senza agenti paralleli** (sessione senza lo strumento per lanciarli): esegui i ruoli uno alla volta, nell'ordine 3 → 1 → 2 → 4 → 5 → 6. Prima di ogni ruolo rileggi solo il suo mandato, tieni il suo referto a parte nella conversazione e non riguardare i precedenti fino all'avvocato: è l'unico modo per tenere i giudizi separati. Dillo all'utente in testa al referto, perché un lettore solo che fa sei parti converge più di sei lettori veri.
- Un secondo giro sulla versione corretta: rilancia solo i ruoli toccati dagli interventi, e nel referto confronta con il giro precedente (cosa è risolto, cosa è nuovo).

---

## Appendice — `scripts/misura.py`

Copia esatta dello script della cartella. Si lancia senza salvarlo: `python3 - MANOSCRITTO <<'EOF' … EOF`.

```python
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
```
