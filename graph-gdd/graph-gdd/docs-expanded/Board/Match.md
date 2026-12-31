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
2. Four tiles of the same colour in a 2 by 2 square are also a match.
3. Every match on the board is found at the same time.
4. Matched tiles go to [[Clear]].
5. Shapes bigger than a line of 3 also make a [[Special tile]].

## Tuning values
| Value | Placeholder |
|---|---|
| Minimum line | 3 |

## Edge cases
- Shapes that share a tile count as one match.
- Special tiles have no colour, so they are never part of a match.
