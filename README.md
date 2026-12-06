# collegio-editoriale

Skill per Claude: sottopone un manoscritto (romanzo, racconto, bozza lunga) a **sei lettori che lavorano separati**
e restituisce **un referto unico**: dove concordano, dove si contraddicono, quali fatti sono sbagliati.

**Solo revisione.** Il collegio legge, misura e giudica: non scrive file, non modifica il testo, non riscrive.
Le decisioni restano all'autore.

## Esempio d'uso

Hai una prima bozza di romanzo e vuoi capire dove cala il ritmo e se la cronologia
dei personaggi regge. Dopo aver [installato la skill](#installazione), allega il
manoscritto o apri la cartella che lo contiene. Il collegio restituisce un referto
unico con i capitoli da rivedere, le divergenze tra i lettori e le incongruenze da
verificare.

### Prompt da copiare

Sostituisci `romanzo.md` con il nome del tuo manoscritto.

```text
Usa la skill collegio-editoriale per leggere romanzo.md e restituiscimi un referto
unico in chat. Prima misura il manoscritto, poi fai lavorare i lettori nei loro ruoli.

Concentrati sul ritmo dei capitoli centrali e sulla coerenza di età, date e luoghi.
Per ogni rilievo indica il capitolo o il passaggio e la prova che lo sostiene.
Segnala quali fatti sono verificati e quali restano da verificare.

Metti in evidenza i giudizi su cui i lettori divergono e chiudi con le tre priorità
per la prossima revisione. Lascia a me le modifiche al manoscritto.
```

## Perché un collegio
Un parere solo è un'opinione; sei pareri uguali sono un'opinione ripetuta. Il collegio funziona perché i lettori
**hanno obiettivi in conflitto**: chi valuta il mercato non ragiona come chi valuta la frase, il lettore ostile ha il
mandato di mollare il libro, l'avvocato quello di difenderlo dagli altri cinque. Tre regole valgono per tutti:

1. si legge il manoscritto, mai un riassunto;
2. ogni rilievo porta una **citazione testuale o un numero**, altrimenti non entra nel referto;
3. i numeri della Fase 0 arrivano a tutti: un lettore che afferma un conteggio diverso diventa sospetto.

## Il flusso

```mermaid
flowchart TD
    M["Fase 0 · misura<br/>parole, capitoli, frasi, blocchi da 5 capitoli"] --> P
    subgraph P["Fase 1 · cinque ruoli in parallelo, ognuno con il suo perimetro"]
        direction LR
        S["Struttura<br/>legge tutto"]
        L["Linea<br/>un agente per blocco"]
        V["Verificatore<br/>non legge: cerca"]
        E["Scout<br/>inizio, centro, fine"]
        O["Lettore ostile<br/>finché regge"]
    end
    P --> A["Fase 2 · avvocato del manoscritto<br/>legge i cinque referti e difende il libro"]
    A --> R["Fase 3 · referto unico in chat"]
```

## I sei lettori

| Ruolo | Cosa legge | Cosa consegna |
|---|---|---|
| **Editor di struttura** | tutto, in ordine | mappa del ritmo a blocchi, punti in cui la storia gira a vuoto, capitoli sovraccarichi, finali doppi |
| **Editor di linea** | solo il suo blocco di 5 capitoli | frase citata, motivo, taglio possibile (mai la riscrittura), e cosa non va toccato |
| **Verificatore** | niente in ordine: grep e script | tabella affermazione · posizione · verdetto · fonte (date, età, luoghi, dati storici e sportivi, regole interne) |
| **Scout editoriale** | inizio, un capitolo centrale, finale | genere, lunghezza rispetto al mercato, libri concorrenti, la frase per venderlo |
| **Lettore ostile** | dall'inizio, finché regge | ogni punto di abbandono con capitolo e motivo, dove si sente l'autore invece del narratore |
| **Avvocato** | i referti degli altri cinque | rilievi da respingere, cure sbagliate, cosa proteggere a tutti i costi, fatti dati per scontati da ricontrollare |

## Esempio

**Richiesta:**
> *"Passa `romanzo.md` al collegio."*

**Fase 0**, output reale di `misura.py` su un testo di prova:
```console
$ python3 scripts/misura.py romanzo.md
parole: 21 · caratteri: 108 · token stimati: ~29
capitoli: 3 (riconosciuti come: romani)
grassetto: 1 · lineette lunghe: 1
lunghezza media frase: 2.6 parole · virgole per punto: 0.14

capitoli più lunghi:
  I                                   6 parole
  II                                  6 parole
  III                                 1 parole

blocchi per l'editor di linea:
  1. I → III
```

**Referto** — estratto di esempio, su un racconto inventato:

> **1. Numeri** · 84.300 parole · 31 capitoli · frase media 17,2 parole · 6 blocchi per l'editor di linea
>
> **2. Convergenze**
> - *Capitoli XII–XIV rallentano* — struttura, ostile e scout, in modo indipendente. L'ostile si ferma a XIII:
>   «Mi sono chiesto per la terza volta perché stessi leggendo del magazzino.» **3 lettori su 5.**
>
> **3. Divergenze**
> - *Il finale aperto.* Lo scout lo considera un rischio commerciale; l'avvocato lo difende come la scelta
>   che regge il libro, citando le due scene del cap. I che lo preparano. Prove più precise: l'avvocato. **Decide l'autore.**
>
> **4. Errori di fatto**
> | Testo | Posizione | Verdetto | Fonte |
> |---|---|---|---|
> | «la finale del '78 a Buenos Aires, sotto la pioggia» | cap. VII | da verificare: le cronache non riportano pioggia | archivi di stampa dell'epoca |
> | Marta ha 34 anni nel 1998 e 41 nel 2003 | cap. III, cap. XX | incoerente: dovrebbero essere 39 | calcolo |
>
> **5. Errori dei lettori**
> - La struttura afferma «tre capitoli sopra le 5.000 parole»: la Fase 0 ne conta uno. Il rilievo sul sovraccarico va ridimensionato.
>
> **6. Priorità**
> | Rilievo | Lettori | Livello |
> |---|---|---|
> | Ritmo XII–XIV | 3 | struttura |
> | Età di Marta | verificatore | fatto |
> | Formula ricorrente «e fu allora che» (14 volte) | linea, ostile | frase |

## Uso

Chiedi a Claude, indicando il file: *"passa il manoscritto al collegio"*, *"revisione editoriale di `bozza.docx`"*,
*"giro di riscontri sul racconto"*. Formati: .md, .txt, .docx. Il testo dopo un titolo "Appunti" è escluso dalla misura.

La misura si può lanciare anche a mano:
```bash
python3 scripts/misura.py romanzo.md              # leggibile
python3 scripts/misura.py romanzo.md --json       # per gli agenti
python3 scripts/misura.py romanzo.md --blocchi 4  # blocchi da 4 capitoli
```
I capitoli vengono riconosciuti come `## I.`, `Capitolo N` oppure titoli `#`/`##`. Se lo script risponde
"nessuno", vanno indicati a mano.

**Costo.** Su un romanzo di 30 capitoli girano una decina di agenti (sei di linea più quattro) e poi l'avvocato.
Senza agenti paralleli i ruoli girano uno alla volta, e il referto lo dichiara in testa.

**Secondo giro.** Sulla versione corretta si rilanciano solo i ruoli toccati dagli interventi; il referto indica
cosa è risolto e cosa è nuovo.

## Installazione

**Claude Code** (tutti i progetti):
```bash
git clone https://github.com/and5irons/collegio-editoriale.git ~/collegio-editoriale
mkdir -p ~/.claude/skills && ln -s ~/collegio-editoriale ~/.claude/skills/collegio-editoriale
```
**Codex**: stesso link simbolico in `~/.agents/skills/` (o in `.agents/skills/` del progetto).
**Claude (app e web)**: carica `dist/SKILL.single.md`, rinominato `SKILL.md`.

## File
- `SKILL.md` — le istruzioni della skill.
- `scripts/misura.py` — la misura della Fase 0, sola lettura.
- `dist/SKILL.single.md` — tutto in un file solo, per caricarla su Claude (app e web).

Licenza MIT, vedi [`LICENSE`](LICENSE).
