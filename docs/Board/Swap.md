---
type: mechanic
system: Board
order: 1
status: draft
owner: Weema
links:
  - triggers: Match
  - requires: Match
  - triggers: Special combo
  - consumes: Move limit
---

## Purpose
The player's only action on the board.

## Rules
1. The player swaps two tiles that share an edge.
2. If either tile now makes a [[Match]], the swap is valid.
3. If both tiles are special, the swap is always valid and starts a [[Special combo]].
4. A valid swap takes 1 from the [[Move limit]].
5. An invalid swap slides back and costs nothing.

## Tuning values
| Value | Placeholder |
|---|---|
| Swap time | 0.2 s |
| Move cost | 1 |

## Edge cases
- Input is ignored until the board has settled.
- Dragging a tile off the board does nothing.
