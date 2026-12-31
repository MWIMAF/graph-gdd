---
type: mechanic
system: Economy
order: 2
status: draft
owner: Weema
links:
  - consumes: Coins
  - creates: Special tile
  - modifies: Move limit
---

## Purpose
Helps with a hard level and gives [[Coins]] a use.

## Rules
1. The player buys and uses a booster with coins.
2. **Head start:** puts one random [[Special tile]] on the board before the level.
3. **Extra moves:** adds to the [[Move limit]] during the level.

## Tuning values
| Value | Placeholder |
|---|---|
| Head start price | 100 |
| Extra moves price | 150 |
| Extra moves given | 5 |

## Edge cases
- If the level closes before the booster is used, the coins are returned.

## Open questions
- Can the player use extra moves more than once per level?
