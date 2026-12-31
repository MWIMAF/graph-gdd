---
type: mechanic
system: Board
order: 4
status: draft
owner: Weema
links:
  - requires: Tile spawner
  - triggers: Match
  - triggers: Shuffle
---

## Purpose
Fills the gaps and keeps the board going.

## Rules
1. Tiles fall straight down into empty cells.
2. If the cell above is blocked, tiles slide in diagonally from the side.
3. New tiles come from the [[Tile spawner]].
4. When everything has landed, the board checks for a [[Match]] again. This is a cascade.
5. With no match and no possible move, [[Shuffle]] starts.

## Tuning values
| Value | Placeholder |
|---|---|
| Fall speed | 12 cells/s |

## Edge cases
- A cell that no tile can reach stays empty until a path opens.
- A long cascade has no limit. It ends when no match is left.
