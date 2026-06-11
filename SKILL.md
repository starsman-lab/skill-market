---
name: skill-market
description: Search and browse a local catalog of Codex-compatible skill and plugin marketplaces. Use when the user wants to find skills, compare skill sources, browse local skill catalogs, search by keyword such as paper, review, debug, ppt, data, frontend, or security, or decide which marketplace or skill repository to install from. This skill currently indexes openai/skills, wshobson/agents, and sickn33/antigravity-awesome-skills.
---

# Local Skill Market V2

Use this skill to search, refresh, and act on a local catalog of skill sources before installing anything.

## Workflow

1. Read [references/sources.md](references/sources.md) for the meaning of each indexed source.
2. Run `scripts/search_catalog.py "<query>"` to search the local catalog.
3. Use filters when needed:
   - `--source openai/skills`
   - `--type skill|plugin|bundle|marketplace`
   - `--installability direct|selective|reference`
4. If the user wants to refresh the catalog, run `scripts/update_catalog.py`.
5. If the user wants installation guidance for a catalog entry, run `scripts/install_from_catalog.py "<slug-or-name>"`.
6. Summarize results in three buckets when useful:
   - directly installable
   - good for selective browsing
   - reference-only for now

## Output guidance

- Prefer concise, actionable search results.
- Include source repo, item type, item name, and a short description when available.
- If a result comes from a large marketplace, say whether it is better as a bundle, plugin, or single skill.
- If the user wants installation, recommend a small shortlist rather than bulk-installing many overlapping items.
- For installation requests, use the installer script output as the source of truth for next steps.

## Files

- `assets/catalog.json` stores the current local market index.
- `scripts/search_catalog.py` searches the local index with optional filters.
- `scripts/update_catalog.py` rebuilds the local index from the configured sources.
- `scripts/install_from_catalog.py` resolves a catalog entry into recommended installation commands or notes.
