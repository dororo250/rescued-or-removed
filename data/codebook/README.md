# Coding guide

This guide explains how to add statements to `data/coded/statements.csv` and label them with narratives from `narratives.csv`.

## What counts as a statement

A public statement about Ukrainian children taken to Russia or to occupied territory, made by:
- a Russian official (the Kremlin, the Foreign Ministry, the children's commissioner, occupation authorities), or
- Russian state media (TASS, RIA Novosti, Russia-1 and similar), or
- pro-Kremlin Telegram channels or accounts, if you decide to include them.

## Where to find statements

- **EUvsDisinfo database** (https://euvsdisinfo.eu): search for cases about Ukrainian children, deportation and evacuation. A good starting point, because cases are already documented.
- **Official transcripts:** kremlin.ru, Foreign Ministry briefings, Lvova-Belova's public statements.
- **State media:** TASS, RIA Novosti.

Save an archived copy of each source page (for example on archive.org or archive.ph) and put its link in `archive_url`, because pages can disappear.

## How to fill in each column

| Column | What to enter |
|---|---|
| `statement_id` | S001, S002, ... |
| `date` | Date of the statement, as YYYY-MM-DD |
| `speaker` | Name, or the outlet if no individual is named |
| `speaker_role` | For example "Foreign Ministry spokesperson" |
| `source_type` | One of: `official`, `state_media`, `telegram`, `other` |
| `outlet` | Where it was published |
| `language` | `ru`, `uk`, `en` or another language code |
| `url`, `archive_url` | Original link and archived copy |
| `quote_original` | The key sentence or two, in the original language |
| `quote_en` | Your English translation |
| `narratives` | One or more codes, separated by `;` (for example `N1;N3`) |
| `coder` | Your initials |
| `notes` | Anything uncertain or worth explaining |

## Coding rules

1. A statement can carry **several narratives**. Code every one that clearly appears.
2. Code what the statement **says**, not what you think the speaker intends.
3. If you're unsure, add the code with a note, and come back to it.
4. After your first 30 statements, re-code 10 of them a week later without looking. If your codes often differ, sharpen the definitions in `narratives.csv`.
5. If you add a new narrative, add it to `narratives.csv` with a definition and indicators.
