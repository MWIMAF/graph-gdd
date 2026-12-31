# Graph GDD

A game design document you read as a map. Select a mechanic to see what it affects and what to recheck if you change it. No code needed.

**[Open it in your browser](https://mwimaf.github.io/graph-gdd/)** or [look at an example first](https://mwimaf.github.io/graph-gdd/#/simple/page/clear). It works best on a computer, in Chrome or Edge.

![The map with one mechanic selected and its links highlighted](images/1-change-one-mechanic.png)

This is a prototype. All numbers in the examples are placeholders.

## How to use it

### 1. Look around
Press **Look at the match-3 examples** on the start screen, then select a box.

- The red lines show what it touches. Everything else fades.
- The panel on the right shows its rules, and **If you change this** lists what to recheck.
- Drag to move the map, scroll or pinch to zoom, and press **Fit** to see everything.
- The tabs at the top switch between GDDs.

### 2. Start your own
Press **+ New GDD** and choose how to start:

- **Empty:** a blank map.
- **Small example:** three connected mechanics to rename or delete.
- **A GDD you already have:** see [Import a GDD](#import-a-gdd).
- **Copy:** everything in the GDD you have open, under a new name.

### 3. Add mechanics
Press **Add mechanic**, name it and choose its system. A system is a group of mechanics that belong together, such as Combat or Economy. Then fill in the boxes: what it is for, its rules, its numbers and what could go wrong.

Type `@` in any text to mention another mechanic. If you rename that mechanic later, every mention follows.

### 4. Connect them
Drag the **+** on a box to another box, then choose how the first one affects the second:

| Word | Meaning |
|---|---|
| triggers | makes it start |
| creates | produces it |
| consumes | uses it up |
| modifies | changes how it works or its values |
| unlocks | makes it available |
| limits | restricts it |
| requires | can't work without it |

### 5. Check
**Check** lists what is missing or not connected yet. **Tidy map** arranges the boxes again. Undo (Ctrl+Z) works for everything, including deleting.

### 6. Save
Press **Save** and choose where to keep the file. **From then on, open that file, not the website.** It holds both your GDD and the tool, and it works without internet.

Your GDD is never uploaded. Your browser also keeps unsaved changes, so closing the page by accident loses nothing.

### 7. Share
- **More > Share a read-only copy** makes a file that anyone can open and nobody can change by accident.
- **More > Print or save as PDF** makes a normal document.

Two people can't edit at the same time, and separate copies can't be merged.

## Import a GDD
Choose **A GDD you already have** on the start screen, or **More > Import a GDD** later.

- **Word (.docx), Markdown or text:** you see every heading and what it becomes: a system, a mechanic or plain text. Change what is wrong, then press **Import GDD**. The document needs headings to become a map.
- **Google Docs:** use File > Download > Microsoft Word first.
- **PDF:** open it in Word or Google Docs and save it as .docx.
- **Another Graph GDD file:** every GDD in it comes along, with its map. Use this to move a file from an older version into the newest one.

A document doesn't say how mechanics affect each other, so you draw the connections yourself. **Check** lists the mechanics that mention each other. Pictures are left out.

## Use it without the website
Download [Graph GDD.zip](share/Graph%20GDD.zip), extract it and double-click `Graph GDD.html`.

In Firefox and Safari, **Save** downloads a new copy each time.

## Keyboard
| Key | Does |
|---|---|
| Tab, Enter | go to a box, open it |
| Arrows | move the map, or switch tabs when a tab is selected |
| `+` `-` `0` | zoom in, zoom out, fit |
| Ctrl+Z, Ctrl+Y | undo, redo |
| Ctrl+S | save |

## For programmers
The examples are also Markdown pages in `docs/` and `docs-expanded/`. This needs Python 3.8 or newer and nothing else.

- `python build.py` checks the pages and builds `index.html`, `dist/map.html` and the linear documents
- `python build.py --pages "My GDD.html" new-folder` turns a saved GDD into Markdown pages, for example to keep in Git
- `python -m unittest` runs the tests

Every push to `main` is checked, tested and published to the website by itself. If a check fails, the website stays as it was. The **Actions** tab shows why.

`python build.py` replaces `index.html` and `dist/map.html`, so keep your own GDD in a file with another name. The page format and the reasons behind it are in [CLAUDE.md](CLAUDE.md).
