# Graph GDD

A prototype game design document where a generated node map is the navigation and short pages are the truth. There are two samples: a simple match-3, and an expanded one that shows the format at the scope of a full game.

## Why this exists
Weema (senior game designer) wants a living GDD that the whole team, especially programmers, can navigate by seeing how mechanics connect. This prototype was started in a Claude chat on 31 December 2026 and handed over here.

## Main rule
A designer never has to see code, a terminal or a file format (Weema's decision). Everything a designer needs is in the map page itself. Python and Markdown are only for programmers.

## Five problems the format has to solve
1. **Messy graphs:** one fixed map of the whole design, grouped by system. Selecting a page highlights its direct links and dims the rest; selecting on the map never moves it, so people keep their place (Weema's decision, it replaced three separate zoom levels). Readers can zoom and pan. The map slides by itself only when a text link or search opens a box that is off screen. At most 15 mechanics per system.
2. **Stale maps:** nobody draws the map. It is generated from the connections.
3. **No reading order:** the Overview page is the entry, and its core loop links to the first pages. Reading paths per role were removed (Weema's decision).
4. **Vague lines:** seven fixed verbs. The page explains the detail. An interaction with its own rules gets its own page (see `Special combo`).
5. **Habits:** one file to double-click, forms instead of a format, and a PDF or linear export for people who want a normal document.

## Commands
- `python build.py` checks the pages and builds `index.html`, `dist/map.html` and one `dist/gdd-linear-*.md` per GDD
- `python build.py --check` checks only; exit code 1 on errors
- `python -m unittest` runs the tests

- `python build.py --pages FILE FOLDER` turns a file saved by the editor into Markdown pages. It never overwrites

## Layout
- `docs/`: the simple match-3. One page per mechanic, file name = page title.
- `docs-expanded/`: the expanded match-3, in the same format. The two GDDs are separate and can't link to each other.
- `build.py`: parser, checks, exports. `GDDS` at the top lists the GDDs in the tabs. Standard library only.
- `template.html`: the map and the editor. Self-contained, no CDN. `build.py` puts the sample data in it.
- `index.html`: generated, a copy of `dist/map.html`. The website doesn't use this copy, see `.github/workflows/deploy.yml`.
- `.github/workflows/deploy.yml`: on every push to `main`, GitHub checks the pages, runs the tests, builds the map and publishes it to https://mwimaf.github.io/graph-gdd/. If a check fails, the website stays as it was. Pull requests are checked but not published. In the repo settings, the Pages source must be "GitHub Actions".
- `dist/`: generated and not in Git. Never edit by hand.
- `DESIGN.md`: the look and the reason for each choice. Read it before changing anything people see.
- `share/`: the folder and zip to give to others. A copy of `dist/map.html`, so renew it after a build.

## How the editor works
- A saved GDD is a copy of the page with new data in `<script id="data">`. One file is both tool and document.
- Every change goes through `change()`, which gives undo and keeps a draft in the browser. Don't edit `ALL` or `D` any other way.
- The shared file (id `graph-gdd-sample`) opens with a start screen. A new GDD starts without the match-3 examples unless someone keeps them. The first Save gives the file its own id, and then the start screen no longer shows.
- An empty GDD has one blank overview and nothing else. Every screen must keep working with no systems and no mechanics.
- Import (`importFile` in `template.html`) reads .docx, .md, .txt and saved Graph GDD files, with no library. Headings become systems, mechanics or text, and the person checks that list first. It never guesses connections: names in the text become mentions, and Check suggests what to connect. Pictures are left out, and the dialog says so.
- Data from an imported Graph GDD goes through `checkedGdd()`, because ids end up in the page. A new field has to be added there too, or importing loses it.
- Older files may still hold `paths` (reading paths). They are ignored.
- Mentions are stored as `[[page id]]` and shown as names, so renaming is safe. In Markdown they are `[[Page name]]`.
- Box positions are stored in `D.geo`. Edits don't move other boxes, except those below a system that grows. `tidy()` arranges everything again.
- The checks exist twice: friendly ones in `template.html`, strict ones in `build.py`. Change both.

## Page format
```
---
type: mechanic          # overview, system or mechanic
system: Board
order: 2
status: draft           # draft, review or approved
owner: Weema
links:
  - triggers: Clear
---
```
Mechanics need the sections Purpose, Rules and Edge cases. Tuning values and Open questions are optional. Use `[[Page name]]` in the text.

Verbs: `triggers`, `creates`, `consumes`, `modifies`, `unlocks`, `limits`, `requires`.
Write each link once, on the page that acts. Changes travel along the arrow, with two exceptions: `requires` travels back to the page that requires, and `consumes` travels both ways.

## Working rules
- After changing a page, run the build and fix errors. Discuss warnings, don't silence them.
- All numbers in the sample are placeholders. Don't treat them as balanced.
- Don't mark a page `approved` unless Weema says so.
- Don't add a verb without asking. A small set is the point.

## Not done yet
- Test the editor: ask a designer who doesn't code to add one mechanic and connect it, without help.
- Editing together at the same time.
- Import: try it on real GDDs. It was only tested with documents made for testing. PDF and Notion exports can't be imported directly.
- Test it: give a programmer one feature in this format and in a normal GDD, ask "What breaks if I change this?", and compare speed and accuracy.
- Try it on a real project. The expanded sample (68 mechanics) shows the scale, but it was written for this format.
- On the expanded map, some links between systems pass behind boxes they don't belong to.
- Nothing checks that the pages match the actual game.
