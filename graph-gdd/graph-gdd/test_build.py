"""Run with: python -m unittest"""
import json
import tempfile
import unittest
from pathlib import Path

import build

BODY = "\n## Purpose\nx\n\n## Rules\nx\n\n## Edge cases\nx\n"


def page(type_="mechanic", system="Board", status="draft", links=(), body=BODY, extra=""):
    head = f"type: {type_}\nstatus: {status}\nowner: A\n{extra}"
    if type_ == "mechanic":
        head += f"system: {system}\n"
    if links:
        head += "links:\n" + "".join(f"  - {x}\n" for x in links)
    return f"---\n{head}---\n{body}"


class Checks(unittest.TestCase):
    def run_pages(self, **changes):
        pages = {
            "Overview": page("overview"), "Board": page("system"),
            "Swap": page(links=["triggers: Match"]), "Match": page(),
        }
        pages.update({k.replace("_", " "): v for k, v in changes.items()})
        with tempfile.TemporaryDirectory() as d:
            for name, text in pages.items():
                Path(d, name + ".md").write_text(text, encoding="utf-8")
            g = build.read(Path(d))
        return g["edges"], "\n".join(g["errors"]), "\n".join(g["warnings"])

    def test_clean(self):
        edges, errors, warnings = self.run_pages()
        self.assertEqual((len(edges), errors, warnings), (1, "", ""))

    def test_missing_page(self):
        self.assertIn("missing page 'Clear'", self.run_pages(Match=page(links=["triggers: Clear"]))[1])

    def test_unknown_verb(self):
        self.assertIn("unknown verb 'causes'", self.run_pages(Swap=page(links=["causes: Match"]))[1])

    def test_orphan(self):
        self.assertIn("Clear.md: orphan", self.run_pages(Clear=page())[2])

    def test_approved_links_to_draft(self):
        text = page(status="approved", links=["triggers: Match"])
        self.assertIn("links to draft page 'Match'", self.run_pages(Swap=text)[2])

    def test_text_mention_without_link(self):
        result = self.run_pages(Clear=page(links=["triggers: Match"], body=BODY + "See [[Swap]]."))
        self.assertIn("mentions [[Swap]]", result[2])

    def test_unreadable_page_is_reported(self):
        self.assertIn("Clear.md: page must start", self.run_pages(Clear="no front matter")[1])

    def test_export_holds_every_gdd(self):
        with tempfile.TemporaryDirectory() as d:
            docs = Path(d, "docs")
            docs.mkdir()
            for name, text in {"Overview": page("overview"), "Board": page("system"),
                               "Swap": page(links=["triggers: Match"]), "Match": page()}.items():
                Path(docs, name + ".md").write_text(text, encoding="utf-8")
            g = build.read(docs)
            build.export([("a", "First", "docs", g), ("b", "Second", "docs", g)], Path(d, "dist"),
                         build.ROOT / "template.html")
            text = Path(d, "dist", "map.html").read_text(encoding="utf-8")
            self.assertIn('"name": "First"', text)
            self.assertIn('"name": "Second"', text)
            self.assertTrue(Path(d, "dist", "gdd-linear-b.md").exists())

    def test_page_text_cannot_end_the_data_block(self):
        with tempfile.TemporaryDirectory() as d:
            docs = Path(d, "docs")
            docs.mkdir()
            Path(docs, "Overview.md").write_text(page("overview", body="</script><b>"), encoding="utf-8")
            build.export([("a", "A", "docs", build.read(docs))], Path(d), build.ROOT / "template.html")
            self.assertNotIn("</script><b>", Path(d, "map.html").read_text(encoding="utf-8"))

    def test_samples_survive_the_editor_format(self):
        """Pages -> editor file -> pages -> editor data must give the same data."""
        with tempfile.TemporaryDirectory() as d:
            gdds = [(gid, gid, folder, build.read(build.ROOT / folder)) for gid, _, folder in build.GDDS]
            build.export(gdds, Path(d, "dist"), build.ROOT / "template.html")
            for (gid, _, _, before), folder in zip(gdds, build.write_pages(Path(d, "dist", "map.html"), Path(d, "out"))):
                after = build.read(folder)
                self.assertEqual((after["errors"], after["warnings"]), ([], []))
                key = lambda e: (e["from"], e["to"], e["verb"])
                self.assertEqual(sorted(after["edges"], key=key), sorted(before["edges"], key=key))
                for pid, p in before["pages"].items():
                    self.assertEqual(build.to_fields(after["pages"][pid]), build.to_fields(p), pid)

    def test_pages_never_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "mine.txt").write_text("x", encoding="utf-8")
            Path(d, "f.html").write_text('<script id="data">{"gdds": []}</script>', encoding="utf-8")
            with self.assertRaises(ValueError):
                build.write_pages(Path(d, "f.html"), Path(d))

    def test_empty_gdd_becomes_pages(self):
        """A GDD that was started from empty, first with nothing in it and then with one lone mechanic."""
        base = {"status": "draft", "owner": "", "text": "", "sections": []}
        home = dict(base, id="overview", title="Overview", type="overview", system="")
        system = dict(base, id="trading", title="Trading", type="system", system="")
        haggle = dict(base, id="haggle", title="Haggle", type="mechanic", system="trading",
                      purpose="", rules="", edge="", questions="", table=[], tuning=[])
        for pages in ([home], [home, system, haggle]):
            data = json.dumps({"gdds": [{"id": "g", "name": "Night Market", "pages": pages, "edges": [],
                                         "paths": [{"role": "Old file", "steps": ["overview"]}]}]})
            with tempfile.TemporaryDirectory() as d:
                Path(d, "f.html").write_text(f'<script id="data">{data}</script>', encoding="utf-8")
                g = build.read(build.write_pages(Path(d, "f.html"), Path(d, "out"))[0])
            self.assertEqual((len(g["pages"]), g["errors"]), (len(pages), []))
            self.assertNotIn("orphan", "\n".join(g["warnings"]))


if __name__ == "__main__":
    unittest.main()
