# Graph GDD

A game design document you read as a map. No code needed. Select a mechanic to see what it affects and what to recheck if you change it.

![The map with one mechanic selected and its links highlighted](images/1-change-one-mechanic.png)

This is a prototype. All numbers in the examples are placeholders.

## Start
Open the web page of this repository, or download [Graph GDD.zip](share/Graph%20GDD.zip), extract it and double-click `Graph GDD.html`. Use Chrome or Edge on a computer. It asks how you want to start:

- **Empty:** a blank map. Add your first mechanic and name the system it belongs to.
- **Small example:** three connected mechanics to rename or delete.
- **A GDD you already have:** import a Word file, Markdown, text or another Graph GDD.
- **Look at the match-3 examples:** a simple and an expanded GDD to look around in.

Press **Save** and choose where to keep the file. From then on, open that file. It is both your GDD and the tool. **+ New GDD**, next to the tabs, adds another one to the same file.

Each GDD has its own tab at the top. A tab reopens on the page you left. Double-click a tab to rename it.

## Import a GDD
Choose **A GDD you already have** when you start, or **More > Import a GDD** later. It opens in its own tab.

- **Word, Markdown or text:** you see every heading and what it becomes: a system, a mechanic or plain text. Change what is wrong, then press **Import GDD**. The document needs headings to become a map.
- **Google Docs:** use File > Download > Microsoft Word first. For a PDF, open it in Word or Google Docs and save it as .docx.
- **Another Graph GDD file:** every GDD in it comes along, with its map. This is also how you move a file from an older version into the newest one.

A document doesn't say how mechanics affect each other, so you draw the connections yourself. **Check** lists the mechanics that mention each other. When you have connected a few, press **Tidy map** to give the lines room. Pictures are left out. The file is read on your own computer and sent nowhere.

## Write
- **Add:** press **Add mechanic**, give it a name and fill in the boxes.
- **Connect:** drag the **+** on a box to another box, then choose how one affects the other.
- **Mention:** type `@` in any text and pick a mechanic. If you rename it later, every mention follows.
- **Check:** the **Check** button lists what is missing or not connected yet.
- **Undo:** Ctrl+Z, or the Undo button. It works for everything, including deleting.

Your GDD is never uploaded, also not on the web page. Changes are also kept in your browser, so closing the page by accident loses nothing. Press **Save** to put them in the file.

## Share
**More > Share a read-only copy** makes a file that anyone can open and nobody can change by accident. **Print or save as PDF** makes a normal document.

Two people can't edit at the same time. If two people change their own copy, the copies aren't merged.

## Use the map
Drag to move, scroll or pinch to zoom, **Fit** to see everything. Select a mechanic to highlight its links. With the keyboard: Tab to a box, Enter to open it, arrows to move, `+` `-` to zoom, `0` to fit.

Boxes stay where they are while you edit. Press **Tidy map** to arrange them again.

## For programmers
The examples are also Markdown pages in `docs/` and `docs-expanded/`. This needs Python 3.8 or newer and nothing else.

- `python build.py` checks the pages and builds `index.html` (the web page), `dist/map.html` and the linear documents
- `python build.py --pages "My GDD.html" new-folder` turns a saved GDD into Markdown pages, for example to keep in Git

`python build.py` replaces `index.html` and `dist/map.html`, so keep your own GDD in a file with another name. The page format and the reasons behind it are in `CLAUDE.md`.
