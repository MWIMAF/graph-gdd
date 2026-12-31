---
type: mechanic
system: Board
order: 4
status: draft
owner: Weema
links:
  - triggers: Match
  - triggers: Shuffle
---

## Purpose
Fills the gaps and keeps the board going.

## Rules
1. Tiles fall straight down into empty cells.
2. New random tiles enter from the top.
3. When everything has landed, the board checks for a [[Match]] again. This is a cascade.
4. With no match and no possible move, [[Shuffle]] starts.

## Tuning values
| Value | Placeholder |
|---|---|
| Fall speed | 12 cells/s |

## Edge cases
- A long cascade has no limit. It ends when no match is left.
