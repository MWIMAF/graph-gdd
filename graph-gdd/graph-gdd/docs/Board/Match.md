---
type: mechanic
system: Board
order: 2
status: draft
owner: Weema
links:
  - triggers: Clear
  - creates: Special tile
---

## Purpose
Decides which tiles count as a match.

## Rules
1. Three or more tiles of the same colour in a straight line are a match.
2. Every match on the board is found at the same time.
3. Matched tiles go to [[Clear]].
4. A line of 4 or more, or an L or T shape, also makes a [[Special tile]].

## Tuning values
| Value | Placeholder |
|---|---|
| Minimum line | 3 |
| Tile colours | 5 |

## Edge cases
- Lines that share a tile (L and T shapes) count as one match.
- Special tiles keep their colour and can be part of a match.
