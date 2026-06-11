# Indexed sources

The local market currently indexes these repositories:

- `openai/skills`
  - Official skills catalog for Codex.
  - Best source for stable, directly installable foundational skills.
- `wshobson/agents`
  - Cross-harness plugin marketplace.
  - Best source for grouped workflow plugins such as debugging, review, CI/CD, backend, and orchestration.
- `sickn33/antigravity-awesome-skills`
  - Very large community skills and plugin library.
  - Best used as a discovery source and for targeted bundle selection, not bulk installation.

## Item types

- `skill`
  - A standalone skill or a skill-like folder.
- `plugin`
  - A grouped plugin or installable bundle.
- `bundle`
  - A curated package of multiple related capabilities.
- `marketplace`
  - A top-level source or index repo.

## Recommendation policy

- Prefer `openai/skills` when a comparable official skill exists.
- Prefer `wshobson/agents` when the user wants broader workflow packages.
- Prefer `antigravity` only for targeted bundles or niche discovery.
