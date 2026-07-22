# Contributing to this journal

This repo is a personal learning journal. Keep it small and useful.

## Adding a topic

1. Create `topics/<kebab-name>.md`.
2. Use the six-section template: What / Why / How / Security / Architecture (Mermaid) / Code examples.
3. Link it from the **Suggested reading order** (or a “Reference” list) in [README.md](README.md).
4. Prefer one clear diagram over a full system design.

## Adding a code example

1. Add a folder under `examples/<name>/` with a short `README.md` (what it shows, how to run).
2. Keep sketches tiny (roughly 20–40 lines of real logic).
3. Link from the relevant topic’s **Code examples** section.
4. Never commit secrets — use `.env` locally (see `.gitignore`).

## Notes vs topics

- **topics/** — durable reference you would re-read in six months.
- **topics/notes.md** — chronological scratch; promote upward when an insight hardens.
