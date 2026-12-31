---
type: mechanic
system: Blockers
order: 5
status: draft
owner: Weema
links:
  - requires: Blocker
  - requires: Clear
---

## Purpose
Adds pressure. Ignoring it makes the board smaller.

## Rules
1. It is a [[Blocker]] with one layer that fills a cell.
2. After each move, if no moss was removed by a [[Clear]], one moss grows onto a tile next to it.
3. If any moss was removed, it doesn't grow that turn.

## Tuning values
| Value | Placeholder |
|---|---|
| Cells grown per move | 1 |

## Edge cases
- It never grows onto a special tile or another blocker.
- When all moss is gone, it doesn't come back.

## Open questions
- Does a move spent on a booster also let it grow?
