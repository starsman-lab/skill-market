# Skill Market

Local skill market for Codex.

This project turns a few skill and plugin repositories into a searchable local catalog so you can compare options before installing anything.

## What it does

- search skills and plugins by keyword
- search with Chinese aliases such as `论文`, `审稿`, `调试`, `前端`, and `数据分析`
- filter by source, item type, and installability
- export search results to Markdown
- install supported entries with one command

## Indexed Sources

- `openai/skills` - official curated skills
- `wshobson/agents` - grouped workflow plugins
- `sickn33/antigravity-awesome-skills` - broad community library

## Quick Start

```bash
python scripts/update_catalog.py
python scripts/search_catalog.py 论文
python scripts/search_catalog.py review --source wshobson/agents --type plugin --markdown review.md
python scripts/install_from_catalog.py openai-docs
```

## Install Behavior

- `openai/skills` entries usually install through the bundled `skill-installer`
- `wshobson/agents` entries are copied into a local market folder when supported
- `sickn33/antigravity-awesome-skills` is best used as a discovery source and for targeted installs

## Project Layout

- `assets/catalog.json` stores the generated catalog
- `scripts/update_catalog.py` rebuilds the catalog from GitHub
- `scripts/search_catalog.py` searches and exports results
- `scripts/install_from_catalog.py` resolves an entry into an install action
- `references/sources.md` explains how the indexed sources are treated

## Notes

- The catalog is curated, not exhaustive
- Refresh it after upstream repositories change
- This repository is intended to be used as a local market layer, not as a replacement for the upstream sources
