---
type: mechanic
system: Economy
order: 2
status: draft
owner: Weema
links:
  - limits: Level map
  - consumes: Coins
---

## Purpose
Gives a loss some weight and sets the length of a session.

## Rules
1. The player needs at least one life to start a level from the [[Level map]].
2. A loss takes one life. The [[Level result]] decides.
3. Lives come back over time, up to the maximum.
4. The player can pay [[Coins]] to fill them at once.

## Tuning values
| Value | Placeholder |
|---|---|
| Maximum | 5 |
| Time for one life | 30 min |
| Refill price | 900 |

## Edge cases
- Lives given as a gift can go above the maximum. The timer then waits.
- Time is checked with the server, so changing the phone clock doesn't help.
