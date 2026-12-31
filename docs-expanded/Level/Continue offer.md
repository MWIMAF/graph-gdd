---
type: mechanic
system: Level
order: 5
status: draft
owner: Weema
links:
  - consumes: Coins
  - modifies: Move limit
---

## Purpose
Gives a player who was close a fair second chance.

## Rules
1. It appears when the [[Level result]] would be a loss.
2. It shows what is still needed to win.
3. Paying with [[Coins]] adds moves to the [[Move limit]], and the level goes on.
4. The price goes up each time in the same level.

## Tuning values
| Value | Placeholder |
|---|---|
| Moves given | 5 |
| First price | 900 |
| Price rise each time | 600 |

## Edge cases
- A player without enough coins sees the shop, then comes back to the same board.
- It must always be easy to refuse. The close button is visible at once.

## Open questions
- Is there a maximum number of continues per level?
