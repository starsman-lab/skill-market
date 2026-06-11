import json
import os
import urllib.parse
import urllib.request


TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")


def fetch_json(url):
    headers = {
        "User-Agent": "Codex",
        "Accept": "application/vnd.github+json",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def github_repo(owner_repo):
    return fetch_json(f"https://api.github.com/repos/{owner_repo}")


def github_contents(owner_repo, path):
    encoded = urllib.parse.quote(path)
    return fetch_json(f"https://api.github.com/repos/{owner_repo}/contents/{encoded}?ref=main")


def build_openai_skills():
    items = []
    repo = "openai/skills"
    items.append(
        {
            "source": repo,
            "source_type": "marketplace",
            "item_type": "marketplace",
            "name": repo,
            "slug": "openai-skills",
            "description": github_repo(repo)["description"],
            "url": f"https://github.com/{repo}",
            "installability": "direct",
        }
    )
    for entry in github_contents(repo, "skills/.curated"):
        if entry["type"] != "dir":
            continue
        items.append(
            {
                "source": repo,
                "source_type": "marketplace",
                "item_type": "skill",
                "name": entry["name"],
                "slug": entry["name"],
                "description": f"Official curated skill from {repo}.",
                "url": entry["html_url"],
                "installability": "direct",
                "aliases": [],
                "install_hint": {
                    "mode": "skill-installer",
                    "repo": repo,
                    "path": f"skills/.curated/{entry['name']}",
                },
            }
        )
    return items


def build_wshobson_agents():
    items = []
    repo = "wshobson/agents"
    items.append(
        {
            "source": repo,
            "source_type": "marketplace",
            "item_type": "marketplace",
            "name": repo,
            "slug": "wshobson-agents",
            "description": github_repo(repo)["description"],
            "url": f"https://github.com/{repo}",
            "installability": "selective",
        }
    )
    for entry in github_contents(repo, "plugins"):
        if entry["type"] != "dir":
            continue
        items.append(
            {
                "source": repo,
                "source_type": "marketplace",
                "item_type": "plugin",
                "name": entry["name"],
                "slug": entry["name"],
                "description": f"Plugin bundle from {repo}.",
                "url": entry["html_url"],
                "installability": "selective",
                "aliases": [],
                "install_hint": {
                    "mode": "repo-folder-copy",
                    "repo": repo,
                    "path": f"plugins/{entry['name']}",
                    "dest_subdir": f"market-wshobson-{entry['name']}",
                },
            }
        )
    return items


def build_antigravity():
    items = []
    repo = "sickn33/antigravity-awesome-skills"
    items.append(
        {
            "source": repo,
            "source_type": "marketplace",
            "item_type": "marketplace",
            "name": repo,
            "slug": "antigravity-awesome-skills",
            "description": github_repo(repo)["description"],
            "url": f"https://github.com/{repo}",
            "installability": "reference",
        }
    )
    for entry in github_contents(repo, "plugins"):
        if entry["type"] != "dir":
            continue
        installability = "selective" if "bundle" in entry["name"] else "reference"
        item_type = "bundle" if "bundle" in entry["name"] else "plugin"
        items.append(
            {
                "source": repo,
                "source_type": "marketplace",
                "item_type": item_type,
                "name": entry["name"],
                "slug": entry["name"],
                "description": f"{item_type.capitalize()} from {repo}.",
                "url": entry["html_url"],
                "installability": installability,
                "aliases": [],
                "install_hint": {
                    "mode": "repo-folder-copy",
                    "repo": repo,
                    "path": f"plugins/{entry['name']}",
                    "dest_subdir": f"market-antigravity-{entry['name']}",
                },
            }
        )
    return items


def main():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(base, "assets", "catalog.json")
    data = []
    data.extend(build_openai_skills())
    data.extend(build_wshobson_agents())
    data.extend(build_antigravity())
    data.sort(key=lambda x: (x["source"], x["item_type"], x["name"]))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Catalog refreshed: {path}")
    print(f"Item count: {len(data)}")


if __name__ == "__main__":
    main()
