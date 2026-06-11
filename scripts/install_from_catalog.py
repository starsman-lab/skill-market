import argparse
import base64
import os
import subprocess
import sys

from catalog_common import github_tree, github_json, load_catalog


def resolve(catalog, query):
    q = query.lower().strip()
    for item in catalog:
        if item.get("slug", "").lower() == q:
            return item
    for item in catalog:
        if item.get("name", "").lower() == q:
            return item
    for item in catalog:
        aliases = " ".join(item.get("aliases", []))
        hay = " ".join([item.get("slug", ""), item.get("name", ""), aliases]).lower()
        if q in hay:
            return item
    return None


def install_repo_folder_copy(item, skill_base):
    hint = item["install_hint"]
    owner_repo = hint["repo"]
    path_prefix = hint["path"].rstrip("/") + "/"
    dest_dir = os.path.join(skill_base, hint["dest_subdir"])
    if os.path.exists(dest_dir):
        raise RuntimeError(f"Destination already exists: {dest_dir}")

    tree = github_tree(owner_repo)
    if tree.get("truncated"):
        raise RuntimeError("Git tree response was truncated.")

    entries = [e for e in tree.get("tree", []) if e.get("type") == "blob" and e.get("path", "").startswith(path_prefix)]
    if not entries:
        raise RuntimeError(f"No files found for {owner_repo}/{path_prefix}")

    for entry in entries:
        rel = entry["path"][len(path_prefix):]
        out_path = os.path.join(dest_dir, *rel.split("/"))
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        blob = github_json(entry["url"])
        if blob.get("encoding") != "base64":
            raise RuntimeError(f"Unexpected encoding for {entry['path']}")
        content = base64.b64decode(blob["content"].replace("\n", ""))
        with open(out_path, "wb") as f:
            f.write(content)
    return dest_dir, len(entries)


def main():
    parser = argparse.ArgumentParser(description="Install a catalog item when supported.")
    parser.add_argument("query", help="Catalog slug or name")
    parser.add_argument("--dest", help="Optional destination skills directory")
    args = parser.parse_args()

    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    catalog = load_catalog(base)
    item = resolve(catalog, args.query)
    if not item:
        print(f'No catalog item matched "{args.query}".')
        raise SystemExit(1)

    print(f"name: {item['name']}")
    print(f"source: {item['source']}")
    print(f"type: {item['item_type']}")
    print(f"installability: {item['installability']}")
    print(f"url: {item['url']}")

    hint = item.get("install_hint")
    if not hint:
        print("install: no automatic install hint available")
        return

    mode = hint.get("mode")
    print(f"install_mode: {mode}")

    if mode == "skill-installer":
        repo = hint.get("repo", "")
        path = hint.get("path", "")
        installer = r"C:\Users\59392\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py"
        cmd = ["python", installer, "--repo", repo, "--path", path]
        if args.dest:
            cmd.extend(["--dest", args.dest])
        print("running_command:")
        print(" ".join(cmd))
        subprocess.run(cmd, check=True)
        return

    if mode == "repo-folder-copy":
        skill_base = args.dest or os.path.expanduser(r"~/.codex/skills")
        dest_dir, count = install_repo_folder_copy(item, skill_base)
        print(f"installed_to: {dest_dir}")
        print(f"file_count: {count}")
        return

    print("install: unsupported hint mode")


if __name__ == "__main__":
    main()
