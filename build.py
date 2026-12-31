#!/usr/bin/env python3
"""Graph GDD builder. Pages are the truth; the map is generated from them.

    python build.py            build index.html, dist/map.html and the linear documents
    python build.py --check    only check the pages (exit code 1 on errors)
    python build.py --pages "My GDD.html" new-folder    editor file to Markdown pages

Needs Python 3.8+ and nothing else.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# The GDDs in the map, in tab order: id, name on the tab, folder.
GDDS = [
    ("simple", "Simple match-3", "docs"),
    ("expanded", "Expanded match-3", "docs-expanded"),
]

VERBS = ["triggers", "creates", "consumes", "modifies", "unlocks", "limits", "requires"]
TYPES = ["overview", "system", "mechanic"]
STATUSES = ["draft", "review", "approved"]
REQUIRED_SECTIONS = ["Purpose", "Rules", "Edge cases"]
# Section title in a page -> name of the box in the editor. Tuning values and the table under Rules are grids.
FIELDS = {"Purpose": "purpose", "Rules": "rules", "Edge cases": "edge", "Open questions": "questions"}
MAX_NODES = 15
WIKILINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")


def slug(text):
    return re.sub(r"[^\w]+", "-", text.strip().lower()).strip("-")


def parse_page(path):
    """Read one page: simple 'key: value' front matter, lists as '  - key: value'."""
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("page must start with a --- block")
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        raise ValueError("the --- block is never closed") from None
    meta, current = {}, None
    for n, line in enumerate(lines[1:end], start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        item = re.match(r"\s*-\s+([^:]+):\s*(.+)$", line)
        pair = re.match(r"([\w-]+):\s*(.*)$", line)
        if item and current:
            if not isinstance(meta[current], list):
                raise ValueError(f"line {n}: '{current}' already has a value, so it can't have a list")
            meta[current].append((item.group(1).strip(), item.group(2).strip()))
        elif pair:
            current = pair.group(1)
            meta[current] = pair.group(2).strip() or []
        else:
            raise ValueError(f"line {n}: can't read '{line.strip()}'")
    return meta, "\n".join(lines[end + 1:]).strip()


def load(docs):
    pages, errors = {}, []
    for path in sorted(docs.rglob("*.md")):
        name = path.relative_to(docs).as_posix()
        try:
            meta, body = parse_page(path)
        except ValueError as e:
            errors.append(f"{name}: {e}")
            continue
        title = path.stem
        pid = slug(title)
        if pid in pages:
            errors.append(f"{name}: same page name as {pages[pid]['file']}")
            continue
        if not isinstance(meta.get("links", []), list):
            errors.append(f"{name}: 'links' must be a list")
            meta["links"] = []
        order = str(meta.get("order") or "999")
        if not order.isdigit():
            errors.append(f"{name}: order must be a whole number")
            order = "999"
        pages[pid] = {
            "id": pid, "title": title, "file": name, "body": body, "order": int(order),
            "type": meta.get("type") or "", "status": meta.get("status") or "",
            "owner": meta.get("owner") or "", "system": slug(meta.get("system") or ""),
            "links": meta.get("links") or [],
        }
    return pages, errors


def analyse(pages, errors):
    errors, warnings, edges = list(errors), [], []

    for p in pages.values():
        f = p["file"]
        if p["type"] not in TYPES:
            errors.append(f"{f}: type must be one of {', '.join(TYPES)}")
        if p["status"] not in STATUSES:
            errors.append(f"{f}: status must be one of {', '.join(STATUSES)}")
        if not p["owner"]:
            warnings.append(f"{f}: no owner")
        if p["type"] == "mechanic":
            system = pages.get(p["system"])
            if not system or system["type"] != "system":
                errors.append(f"{f}: system must name an existing system page")
            headings = re.findall(r"^## (.+?)\s*$", p["body"], re.M)
            for section in REQUIRED_SECTIONS:
                if section not in headings:
                    warnings.append(f"{f}: missing section '{section}'")
        elif p["links"]:
            errors.append(f"{f}: only mechanics can have links")

        seen = set()
        for verb, target in p["links"] if p["type"] == "mechanic" else []:
            tid = slug(target.strip("[]\"' "))
            if verb not in VERBS:
                errors.append(f"{f}: unknown verb '{verb}' (use {', '.join(VERBS)})")
            elif tid not in pages:
                errors.append(f"{f}: links to missing page '{target}'")
            elif pages[tid]["type"] != "mechanic":
                errors.append(f"{f}: '{verb}: {target}' must point to a mechanic")
            elif tid == p["id"]:
                errors.append(f"{f}: links to itself")
            elif (verb, tid) in seen:
                warnings.append(f"{f}: '{verb}: {target}' is listed twice")
            else:
                seen.add((verb, tid))
                edges.append({"from": p["id"], "to": tid, "verb": verb})
                if p["status"] == "approved" and pages[tid]["status"] == "draft":
                    warnings.append(f"{f}: approved, but links to draft page '{pages[tid]['title']}'")

    linked = {frozenset((e["from"], e["to"])) for e in edges}
    connected = {i for pair in linked for i in pair}
    mechanics = sum(p["type"] == "mechanic" for p in pages.values())
    for p in pages.values():
        for target, _ in WIKILINK.findall(p["body"]):
            tid = slug(target)
            if tid not in pages:
                errors.append(f"{p['file']}: text mentions missing page [[{target}]]")
            elif (p["type"] == "mechanic" and pages[tid]["type"] == "mechanic"
                  and tid != p["id"] and frozenset((p["id"], tid)) not in linked):
                w = f"{p['file']}: text mentions [[{target}]] but neither page links the other"
                if w not in warnings:
                    warnings.append(w)
        if p["type"] == "mechanic" and p["id"] not in connected and mechanics > 1:
            warnings.append(f"{p['file']}: orphan, nothing connects to it")

    overviews = [p for p in pages.values() if p["type"] == "overview"]
    if len(overviews) != 1:
        errors.append(f"there must be exactly one overview page (found {len(overviews)})")
    systems = [p for p in pages.values() if p["type"] == "system"]
    if len(systems) > MAX_NODES:
        warnings.append(f"the map has {len(systems)} systems, more than {MAX_NODES}")
    for s in systems:
        count = sum(p["system"] == s["id"] and p["type"] == "mechanic" for p in pages.values())
        if count > MAX_NODES:
            warnings.append(f"{s['file']}: {count} mechanics, more than {MAX_NODES}; split this system")
        if not count:
            warnings.append(f"{s['file']}: system has no mechanics")
    return edges, errors, warnings


def plain(lines):
    """Text for the editor: links by page id, no Markdown marks. Returns its style and the text."""
    lines = [x.strip() for x in lines if x.strip()]
    style = "text"
    for name, mark in (("list", r"[-*] "), ("steps", r"\d+\. ")):
        if lines and all(re.match(mark, x) for x in lines):
            style, lines = name, [re.sub("^" + mark, "", x) for x in lines]
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", "\n".join(lines))
    return style, WIKILINK.sub(lambda m: f"[[{slug(m[1])}{'|' + m[2] if m[2] else ''}]]", text)


def table(lines):
    rows = [[c.strip() for c in x.strip().strip("|").split("|")] for x in lines if x.startswith("|")]
    return [[plain([c])[1] for c in r] for r in rows if not all(re.fullmatch(r":?-+:?", c) for c in r)]


def to_fields(p):
    """Split a page into the boxes that the editor shows."""
    parts = re.split(r"^## (.+?)\s*$", p["body"], flags=re.M)
    out = {"text": plain(parts[0].splitlines())[1], "sections": []}
    if p["type"] == "mechanic":
        out.update({name: "" for name in FIELDS.values()}, table=[], tuning=[])
    for title, body in zip(parts[1::2], parts[2::2]):
        lines = body.splitlines()
        if p["type"] == "mechanic" and title == "Tuning values":
            out["tuning"] = table(lines)[1:]
        elif p["type"] == "mechanic" and title in FIELDS:
            out[FIELDS[title]] = plain([x for x in lines if not x.startswith("|")])[1]
            if title == "Rules":
                out["table"] = table(lines)
        else:
            style, text = plain(lines)
            out["sections"].append({"title": title, "style": style, "text": text})
    return out


def to_markdown(p, titles, edges):
    """The page file for one page from the editor."""
    def md(text):
        return re.sub(r"\[\[([^\]|]+)(\|[^\]]+)?\]\]", lambda m: f"[[{titles.get(m[1], m[1])}{m[2] or ''}]]", text)

    def block(text, style):
        lines = [md(x.strip()) for x in text.splitlines() if x.strip()]
        if style == "list":
            return "\n".join("- " + x for x in lines)
        if style == "steps":
            return "\n".join(f"{n}. {x}" for n, x in enumerate(lines, 1))
        return "\n\n".join(lines)

    def grid(rows):
        rows = [[md(c).replace("|", "/").replace("\n", " ") for c in r] for r in rows]
        return "\n".join("| " + " | ".join(r) + " |" for r in [rows[0], ["---"] * len(rows[0])] + rows[1:])

    head = [f"type: {p['type']}"]
    if p["type"] == "mechanic":
        head.append(f"system: {titles[p['system']]}")
    head += [f"order: {p['order']}", f"status: {p['status']}"] + ([f"owner: {p['owner']}"] if p["owner"] else [])
    links = [f"  - {e['verb']}: {titles[e['to']]}" for e in edges if e["from"] == p["id"]]
    if links:
        head += ["links:"] + links
    out = ["---\n" + "\n".join(head) + "\n---"]
    if p.get("text"):
        out.append(block(p["text"], "text"))
    if p["type"] == "mechanic":
        for title, name in FIELDS.items():
            body = block(p[name], {"purpose": "text", "rules": "steps"}.get(name, "list"))
            if name == "rules" and p["table"]:
                body += "\n\n" + grid(p["table"])
            if body or title in REQUIRED_SECTIONS:
                out.append(f"## {title}\n{body}")
            if name == "rules" and p["tuning"]:
                out.append("## Tuning values\n" + grid([["Value", "Placeholder"]] + p["tuning"]))
    out += [f"## {x['title']}\n{block(x['text'], x['style'])}" for x in p["sections"]]
    return "\n\n".join(out) + "\n"


def write_pages(source, target):
    """Turn a file saved by the editor into Markdown pages, one folder per GDD."""
    found = re.search(r'<script id="data"[^>]*>(.*?)</script>', source.read_text(encoding="utf-8"), re.S)
    if not found:
        raise ValueError("this file has no GDD in it")
    if target.exists() and any(target.iterdir()):
        raise ValueError(f"{target} is not empty. Choose a new folder, so nothing is overwritten")
    folders = []
    for g in json.loads(found[1])["gdds"]:
        folder = target / (slug(g["name"]) or g["id"])
        if folder in folders:
            folder = target / g["id"]
        folders.append(folder)
        titles, counts = {p["id"]: p["title"] for p in g["pages"]}, {}
        for p in g["pages"]:
            key = p["system"] if p["type"] == "mechanic" else p["type"]
            counts[key] = counts.get(key, 0) + 1
            where = folder / titles[p["system"]] if p["type"] == "mechanic" else (
                folder / p["title"] if p["type"] == "system" else folder)
            path = where / (p["title"] + ".md")
            if folder.resolve() not in path.resolve().parents or re.search(r"[\\/]", p["title"]):
                raise ValueError(f"'{p['title']}' can't be used as a file name")
            where.mkdir(parents=True, exist_ok=True)
            path.write_text(to_markdown(dict(p, order=counts[key]), titles, g["edges"]), encoding="utf-8")
    return folders


def in_order(pages):
    key = lambda p: (p["order"], p["title"])
    result = [p for p in pages.values() if p["type"] == "overview"]
    for s in sorted((p for p in pages.values() if p["type"] == "system"), key=key):
        result.append(s)
        result += sorted((p for p in pages.values()
                          if p["type"] == "mechanic" and p["system"] == s["id"]), key=key)
    return result


def linear(pages, edges):
    out = ["<!-- Generated by build.py. Edit the pages in docs/, not this file. -->"]
    for p in in_order(pages):
        level = "##" if p["type"] == "mechanic" else "#"
        out += [f"{level} {p['title']}", f"*{p['type']} · {p['status']} · owner: {p['owner'] or 'none'}*"]
        body = WIKILINK.sub(lambda m: m[2] or m[1], p["body"])
        out.append(re.sub(r"^#", level, body, flags=re.M) if p["type"] == "mechanic" else body)
        rel = [f"- {e['verb']} **{pages[e['to']]['title']}**" for e in edges if e["from"] == p["id"]]
        rel += [f"- **{pages[e['from']]['title']}** {e['verb']} this" for e in edges if e["to"] == p["id"]]
        if rel:
            out += [f"{level}## Connections" if level == "#" else "### Connections", "\n".join(rel)]
    return "\n\n".join(out) + "\n"


def read(docs):
    """Read and check one GDD."""
    pages, errors = load(docs)
    edges, errors, warnings = analyse(pages, errors)
    return {"pages": pages, "edges": edges, "errors": errors, "warnings": warnings}


def export(gdds, dist, template):
    """One map.html with every GDD in it, and one linear document per GDD."""
    data = {"id": "graph-gdd-sample", "gdds": [{
        "id": gid, "name": name,
        "pages": [dict({k: p[k] for k in ("id", "title", "type", "status", "owner", "system")},
                       **to_fields(p)) for p in in_order(g["pages"])],
        "edges": g["edges"],
    } for gid, name, _, g in gdds]}
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    dist.mkdir(parents=True, exist_ok=True)
    page = template.read_text(encoding="utf-8").replace("/*DATA*/", payload)
    (dist / "map.html").write_text(page, encoding="utf-8")
    for gid, _, _, g in gdds:
        (dist / f"gdd-linear-{gid}.md").write_text(linear(g["pages"], g["edges"]), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="Build the design map from the pages.")
    ap.add_argument("--check", action="store_true", help="check the pages without building")
    ap.add_argument("--pages", nargs=2, type=Path, metavar=("FILE", "FOLDER"),
                    help="turn a file saved by the editor into Markdown pages in a new folder")
    args = ap.parse_args()
    if args.pages:
        try:
            for folder in write_pages(*args.pages):
                print(f"Wrote {folder}")
        except (OSError, ValueError) as e:
            print(f"ERROR   {e}")
            return 1
        return 0
    gdds = [(gid, name, folder, read(ROOT / folder)) for gid, name, folder in GDDS]
    failed = False
    for _, name, folder, g in gdds:
        for kind in ("errors", "warnings"):
            for message in g[kind]:
                print(f"{kind[:-1].upper():<8}{folder}: {message}")
        print(f"{name}: {len(g['pages'])} pages, {len(g['edges'])} links, "
              f"{len(g['errors'])} errors, {len(g['warnings'])} warnings")
        failed = failed or bool(g["errors"])
    if failed:
        print("Fix the errors first." if args.check else "Nothing was built. Fix the errors first.")
        return 1
    if not args.check:
        export(gdds, ROOT / "dist", ROOT / "template.html")
        shutil.copyfile(ROOT / "dist" / "map.html", ROOT / "index.html")  # the page GitHub Pages shows
        print("Built index.html, dist/map.html and the linear documents")
    return 0


if __name__ == "__main__":
    sys.exit(main())
