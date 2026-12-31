---
type: mechanic
system: Board
order: 1
status: draft
owner: Weema
links:
  - triggers: Match
  - requires: Match
  - triggers: Rainbow
  - triggers: Special combo
  - consumes: Move limit
---

## Purpose
The player's main action on the board.

## Rules
1. The player swaps two tiles that share an edge.
2. If either tile now makes a [[Match]], the swap is valid.
3. Swapping a [[Rainbow]] with a normal tile is always valid and fires the rainbow.
4. Swapping two special tiles is always valid and starts a [[Special combo]].
5. A valid swap takes 1 from the [[Move limit]]. An invalid swap slides back and costs nothing.

## Tuning values
| Value | Placeholder |
|---|---|
| Swap time | 0.2 s |
| Move cost | 1 |

## Edge cases
- Input is ignored until the board has settled.
- A tile held by [[Ice]] can't be swapped, even with a special tile.
