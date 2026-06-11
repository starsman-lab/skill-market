import json
import os
import urllib.parse
import urllib.request


def load_catalog(base_dir):
    path = os.path.join(base_dir, "assets", "catalog.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def get_token():
    return os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")


def github_request(url, accept="application/vnd.github+json"):
    headers = {
        "User-Agent": "Codex",
        "Accept": accept,
    }
    token = get_token()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def github_json(url):
    return json.loads(github_request(url).decode("utf-8"))


def github_contents(owner_repo, path):
    encoded = urllib.parse.quote(path)
    return github_json(f"https://api.github.com/repos/{owner_repo}/contents/{encoded}?ref=main")


def github_tree(owner_repo, ref="main"):
    return github_json(f"https://api.github.com/repos/{owner_repo}/git/trees/{ref}?recursive=1")
