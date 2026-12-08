# Meta-Prompts: sechs Vorlagen, mit denen dein Agent besser wird

Aus Block 6: Die Meta-Schleife. Dateiformate geprüft mit OpenCode 2.4.5 (Stand 07.12.2026). Im Block nutzt du 1 und 2 und wählst 3 oder 4. Die Prompts 5 und 6 sind zum Mitnehmen. Funktioniert genauso in Claude Code, nur die Ordner heißen dort `.claude/` statt `.opencode/` und `CLAUDE.md` statt `AGENTS.md`.

Die Schleife: **arbeiten → Retro → Datei → besser arbeiten.**

Platzhalter in spitzen Klammern ersetzt du selbst.

---

## 1. Retro

**Wann:** nach einem Nachtlauf, nach einer langen Session, nach einem Fehler, der dich geärgert hat.
**Agent:** `plan` (ändert nichts).

```
Mach eine Retro auf die Arbeit seit <Commit, Tag oder Branch>.
Lies git log --oneline <ref>..HEAD und, falls vorhanden, PROGRESS.md, den Abschlussbericht und docs/luecken.md.
Antworte in drei Teilen:
1. Was lief gut (höchstens 3 Punkte, mit Beleg aus Log oder Diff).
2. Was fehlte: je Lücke eine Art (Regel, Ablauf, Wissen, Werkzeug, Prüfung).
3. Vorschläge: höchstens 3 neue Zeilen für AGENTS.md, je ein Satz, als prüfbare Regel.
Ändere nichts. Erfinde keine Belege.
```

**Was du danach tust:** höchstens 3 Zeilen selbst in `AGENTS.md` eintragen. Wünsche ("sorgfältiger arbeiten") streichen.

---

## 2. Mach daraus einen Command

**Wann:** Du hast denselben Prompt zum dritten Mal getippt.
**Agent:** `build`.

```
Mach aus dem Prompt, den wir gerade mehrfach benutzt haben, einen Command in .opencode/commands/<name>.md.
Frontmatter: description (ein Satz) und agent (<plan oder build>).
Was sich je Aufruf ändert, kommt als $1, $2 oder $ARGUMENTS.
Daten, die immer gebraucht werden, holst du mit !`<lesender Befehl>` direkt in den Prompt.
Nur lesende Befehle in !`...`. Zeig mir die Datei, bevor du fertig meldest.
```

**Prüfen:** Im TUI `/` tippen, der Command erscheint (sonst OpenCode neu starten). Mit dem Übungsmodell aufrufen: Du siehst den fertigen Prompt. Mit `opencode run "/name"` läuft der Command nicht, nur im TUI.
**Achtung:** `` !`...` ``-Zeilen laufen vor dem Modell und an den Rechten vorbei. Nie `git push`, `rm` oder Ähnliches.

---

## 3. Mach daraus einen Skill

**Wann:** Der Agent kannte Fachwissen nicht, das irgendwo im Repo steht, aber nicht in jede Anfrage gehört.
**Agent:** `build`.

```
Schreib das Fachwissen zu <Thema> als Skill nach .opencode/skills/<name>/SKILL.md.
Frontmatter: name: <name> und description. Die description sagt in einem Satz, WANN der Skill benutzt wird: "Benutzen, wenn ..." mit Dateien und Aufgaben.
Darunter höchstens 5 bis 10 Schritte: wo die Regeln stehen, was bei Widerspruch gilt, wie man prüft.
Verweise auf die Quelldokumente, schreib sie nicht ab.
```

**Prüfen:** Ordnername, `name:` und Aufruf sind gleich. Das Modell sieht vorher nur Name und Beschreibung, darum entscheidet die Beschreibung.

---

## 4. Eigener Agent

**Wann:** Eine Lücke betrifft Rechte, Modell oder Schrittgrenze, also *was der Agent darf*, nicht was er weiß.
**Agent:** `build`.

```
Kopiere .opencode/agents/<vorlage>.md nach .opencode/agents/<neu>.md und ändere nur diese Dinge:
1. <Änderung 1, z. B. steps 300>
2. <Änderung 2, z. B. edit tests/* deny, danach edit tests/test_nacht_*.py allow>
3. <Änderung 3, z. B. skill sla-regeln allow>
Alle anderen Regeln bleiben wörtlich gleich. Kein Text unter dem Frontmatter.
Zeig mir den Diff zur Vorlage.
```

**Prüfen:** `opencode debug agents` zeigt den Agent. Je Änderung ein Test, der abgelehnt und einer, der erlaubt wird. `diff` zur Vorlage zeigt nur deine Änderungen.
**Achtung:** Text unter dem Frontmatter ersetzt in OpenCode den ganzen Basis-Prompt. Rechte: Die letzte passende Regel gewinnt.

---

## 5. Interview vor der Arbeit

**Wann:** Eine Aufgabe ist unklar, oder du merkst, dass du selbst noch nicht weißt, was "fertig" heißt.
**Agent:** `plan`.

```
Hier ist eine Aufgabe: <Aufgabe oder Ticket>.
Bevor du irgendetwas planst: Stell mir höchstens 5 Fragen, deren Antworten das Ergebnis am stärksten ändern.
Mindestens eine Frage muss klären, woran wir merken, dass die Aufgabe erledigt ist.
Warte auf meine Antworten. Erst dann planst du.
```

**Was du danach tust:** Antworten geben. Kannst du die Frage nach "erledigt" nicht beantworten, gehört die Aufgabe noch nicht zum Agent.

---

## 6. Feindliches Selbst-Review

**Wann:** bevor du einen Diff übernimmst, den ein Agent gebaut hat.
**Agent:** `plan`, am besten in einer neuen Session oder mit einem anderen Modell.

```
Du bist jetzt ein strenger Reviewer, der diesen Diff ablehnen will:
<git diff ... oder Branch>
Finde die drei stärksten Gründe für eine Ablehnung, jeweils mit Datei:Zeile und Beleg aus <Richtlinien, Tests, Ticket>.
Wenn du keinen echten Grund findest, sag das. Erfinde keine.
```

**Was du danach tust:** Jeden Grund selbst im Diff ansehen. Ein Selbst-Review ersetzt keinen unabhängigen Prüfer (Skript, Tests, Mensch).

---

## Welche Lücke, welcher Prompt?

| Lücke | Prompt |
|---|---|
| Ich weiß nicht, was schiefging | 1 Retro |
| Regel fehlte | 1 Retro, dann Zeile in `AGENTS.md` |
| Ich tippe immer dasselbe | 2 Command |
| Fachwissen fehlte | 3 Skill |
| Agent durfte zu viel oder zu wenig | 4 Eigener Agent |
| Aufgabe unklar | 5 Interview |
| Ergebnis zu schön | 6 Feindliches Selbst-Review |
