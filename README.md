# OpenCode Grundkurs: Kursmaterial

Material zum Seminar "OpenCode Grundkurs: die smarte Claude-Alternative" (07. und 08.12.2026), OpenCode 2.4.5.

## Zwei Repos

| Repo | Wofür |
|---|---|
| **opencode-kursmaterial** (dieses hier) | Workbook, Folien, Prompts, Vorlagen, Bausteine, Rettungsdateien |
| **[ticketdesk](https://github.com/k-khvastow/ticketdesk)** | Das Übungs-Repo, in dem du arbeitest. Die Branches `stand-nach-block-1` bis `-9` sind die Zwischenstände der Blöcke |

Beide Repos sind privat. Du brauchst die Einladung zu beiden (GitHub-Name an Kirill).

## Einmal klonen

```bash
git clone https://github.com/k-khvastow/opencode-kursmaterial.git ~/opencode-kursmaterial
```

```bash
git clone https://github.com/k-khvastow/ticketdesk.git ~/ticketdesk
```

Der Ordner `~/opencode-kurs` aus dem Workbook (dein `mein-workflow.md`) ist ein anderer Ordner. Lass ihn getrennt.

## Neuen Stand holen

Wenn Kirill sagt "ich habe etwas aktualisiert":

```bash
git -C ~/opencode-kursmaterial pull
```

## Was wo liegt

```
tag1/
  01_Workbook_Tag1.pdf   Dein Arbeitsheft für Block 0 bis 4
  02_Prompts/            Eine Seite je Block, im Browser öffnen, jeder Prompt mit Kopierknopf
  03_Folien_Tag1.pdf     Die Folien zum Nachlesen
  vorlagen/              Block 1: opencode.jsonc (nach ~/.config/opencode/) und cli.json
  rettung/B3/            Fertige Harness-Dateien aus Block 3, nur wenn Kirill oder das Workbook es sagt
  bausteine/B2/, B4/     Dieselben Dateien, die das Workbook mit "git checkout origin/..." holt
```

Wo das Workbook "aus dem Zip" sagt, nimm den gleichen Ordner aus `tag1/`, zum Beispiel im ticketdesk-Ordner:

```bash
cp -R ~/opencode-kursmaterial/tag1/bausteine/B2/. .
```

Achtung: `.opencode/` ist ein versteckter Ordner (Finder: Cmd+Shift+Punkt).

```
tag2/
  01_Workbook_Tag2.pdf   Dein Arbeitsheft für Block 5 bis 10 und den Abschluss
  02_Prompts/            Eine Seite je Block, im Browser öffnen, jeder Prompt mit Kopierknopf
  03_Folien_Tag2.pdf     Die Folien zum Nachlesen
  vorlagen/              Block 6: Meta-Prompts zum Mitnehmen
  b7-mcp/                Block 7: Übungsordner mit SQLite-Datenbank und Musterlösungen (Python, Java)
  bausteine/B8/rag/      Block 8: RAG-Baukasten
```

Tag 2 arbeitest du in deinem eigenen Repo, nicht im ticketdesk. Den Block-7-Ordner kopierst du so:

```bash
mkdir -p ~/opencode-kurs && cp -R ~/opencode-kursmaterial/tag2/b7-mcp ~/opencode-kurs/
```

## Wichtig

- Firma, Personen und Daten sind erfunden.
- Deinen API-Schlüssel bekommst du im Schlüssel-Handout. Er gehört nie in eine Datei in einem Repo.
