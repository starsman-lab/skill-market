# skill-market

Local skill catalog for Codex.

This project turns several skill and plugin marketplaces into a searchable local index so you can:

- find relevant skills quickly
- compare sources before installing
- refresh the catalog from GitHub
- export search results to Markdown
- install supported entries from the catalog

## Indexed sources

- `openai/skills`
- `wshobson/agents`
- `sickn33/antigravity-awesome-skills`

## Features

- keyword search
- Chinese alias search for terms like `paper`, `review`, `debug`, `frontend`, `data`
- filters for source, item type, and installability
- Markdown export of search results
- one-command install for supported catalog items

## Usage

```bash
python scripts/update_catalog.py
python scripts/search_catalog.py paper
python scripts/search_catalog.py review --source wshobson/agents --type plugin --markdown review.md
python scripts/install_from_catalog.py openai-docs
```

## Installation behavior

- `openai/skills` items usually install through the bundled `skill-installer`.
- `wshobson/agents` and `sickn33/antigravity-awesome-skills` entries are treated as selective sources and may install as repository folders when supported.

## Notes

- The catalog is intentionally curated, not exhaustive.
- Refresh the catalog after upstream repositories change.
