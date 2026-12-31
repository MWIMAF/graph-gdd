---
type: mechanic
system: Level
order: 7
status: draft
owner: Weema
links:
  - requires: Level result
  - modifies: Tile spawner
---

## Purpose
Keeps a stuck player from giving up.

## Rules
1. It counts losses in a row on the same level, using the [[Level result]].
2. After enough losses, the [[Tile spawner]] makes the colours the player needs a little more common.
3. It resets when the player wins.

## Tuning values
| Value | Placeholder |
|---|---|
| Losses before it starts | 4 |
| Weight added per loss | 5% |
| Most weight added | 20% |

## Edge cases
- It never makes a level harder than its normal setup.
- It is off in competitive events, so races stay fair.

## Open questions
- Do we tell the player that it is on?
