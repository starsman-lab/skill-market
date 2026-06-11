import json
import os
import sys
import argparse
from typing import List


def load_catalog():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(base, "assets", "catalog.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


ALIASES = {
    "论文": "paper reader academic research pdf citation reviewer nature",
    "读论文": "paper reader academic research pdf",
    "文献": "paper academic research citation pdf",
    "审稿": "review reviewer comments critique comprehensive-review",
    "调试": "debug debugging error diagnostics toolkit",
    "前端": "frontend ui browser playwright screenshot design",
    "数据分析": "data analytics jupyter notebook database",
    "数据库": "database schema design migrations",
    "安全": "security threat model best practices",
    "部署": "deploy deployment cicd cloud infrastructure",
    "演示文稿": "ppt presentation slides documents",
    "ppt": "ppt presentation slides paper2ppt",
}


def expand_query(query: str) -> str:
    parts: List[str] = [query]
    lower = query.lower()
    for key, value in ALIASES.items():
        if key in query or key in lower:
            parts.append(value)
    return " ".join(parts)


def score(item, query):
    haystacks = [
        item.get("name", ""),
        item.get("slug", ""),
        item.get("description", ""),
        item.get("source", ""),
        item.get("item_type", ""),
    ]
    text = " ".join(haystacks).lower()
    terms = [t for t in query.lower().split() if t]
    if not terms:
        return 0
    total = 0
    for term in terms:
        if term in item.get("name", "").lower():
            total += 5
        elif term in item.get("slug", "").lower():
            total += 4
        elif term in item.get("description", "").lower():
            total += 2
        elif term in text:
            total += 1
    return total


def parse_args():
    parser = argparse.ArgumentParser(description="Search the local skill market catalog.")
    parser.add_argument("query", nargs="*", help="Search terms")
    parser.add_argument("--source", dest="source")
    parser.add_argument("--type", dest="item_type")
    parser.add_argument("--installability", dest="installability")
    parser.add_argument("--limit", dest="limit", type=int, default=20)
    parser.add_argument("--markdown", dest="markdown")
    return parser.parse_args()


def matches_filters(item, args):
    if args.source and item.get("source") != args.source:
        return False
    if args.item_type and item.get("item_type") != args.item_type:
        return False
    if args.installability and item.get("installability") != args.installability:
        return False
    return True


def main():
    args = parse_args()
    query = " ".join(args.query).strip()
    if not query:
        print("Usage: python search_catalog.py <query> [--source ...] [--type ...] [--installability ...] [--limit N]")
        raise SystemExit(1)
    expanded_query = expand_query(query)

    rows = []
    for item in load_catalog():
        if not matches_filters(item, args):
            continue
        item_score = score(item, expanded_query)
        if item_score > 0:
            rows.append((item_score, item))

    rows.sort(key=lambda x: (-x[0], x[1]["source"], x[1]["name"]))

    if not rows:
        print(f'No catalog items matched "{query}".')
        return

    selected = rows[: args.limit]

    if args.markdown:
        with open(args.markdown, "w", encoding="utf-8") as f:
            f.write(f"# Skill Market Search\n\n")
            f.write(f"- query: `{query}`\n")
            if args.source:
                f.write(f"- source: `{args.source}`\n")
            if args.item_type:
                f.write(f"- type: `{args.item_type}`\n")
            if args.installability:
                f.write(f"- installability: `{args.installability}`\n")
            f.write("\n")
            for idx, (_, item) in enumerate(selected, start=1):
                f.write(f"## {idx}. {item['name']}\n\n")
                f.write(f"- slug: `{item['slug']}`\n")
                f.write(f"- source: `{item['source']}`\n")
                f.write(f"- type: `{item['item_type']}`\n")
                f.write(f"- installability: `{item['installability']}`\n")
                f.write(f"- description: {item['description']}\n")
                f.write(f"- url: {item['url']}\n\n")
        print(f"Markdown exported: {args.markdown}")
        return

    for idx, (_, item) in enumerate(selected, start=1):
        print(f"{idx}. [{item['installability']}] {item['name']} ({item['item_type']})")
        print(f"   slug: {item['slug']}")
        print(f"   source: {item['source']}")
        print(f"   desc: {item['description']}")
        print(f"   url: {item['url']}")


if __name__ == "__main__":
    main()
