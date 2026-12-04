# collegio-editoriale

Skill per Claude: sottopone un manoscritto (romanzo, racconto, bozza lunga) a sei lettori che lavorano separati
— struttura, linea, verificatore dei fatti, scout editoriale, lettore ostile, avvocato del manoscritto — e
restituisce **un referto unico**: convergenze, divergenze, errori di fatto, errori dei lettori, priorità.

**Solo revisione.** Il collegio legge, misura e giudica: non scrive file, non modifica il testo, non riscrive.
Le decisioni restano all'autore.

## Uso
Chiedi a Claude: *"passa il manoscritto `romanzo.md` al collegio"*. Formati: .md, .txt, .docx.

Prima di leggere, la skill misura il testo (parole, capitoli, ritmo delle frasi):
```bash
python3 scripts/misura.py romanzo.md          # leggibile
python3 scripts/misura.py romanzo.md --json   # per gli agenti
```

## File
- `SKILL.md` — le istruzioni della skill.
- `scripts/misura.py` — la misura della Fase 0, sola lettura.
- `dist/SKILL.single.md` — tutto in un file solo, per caricarla sull'account Claude.

Licenza MIT (vedi `LICENSE` nella cartella principale).
