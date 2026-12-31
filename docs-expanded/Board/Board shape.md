---
type: mechanic
system: Board
order: 6
status: draft
owner: Weema
links:
  - limits: Swap
  - modifies: Refill
---

## Purpose
Lets level designers give each level its own layout.

## Rules
1. A board is a grid where any cell can be a hole.
2. A [[Swap]] can't cross a hole.
3. The level sets which cells drop new tiles and which way tiles fall during [[Refill]].

## Tuning values
| Value | Placeholder |
|---|---|
| Largest board | 9 by 9 |
| Smallest board | 5 by 5 |

## Edge cases
- Every normal cell must be reachable by falling tiles. The level editor should refuse a layout that breaks this.
