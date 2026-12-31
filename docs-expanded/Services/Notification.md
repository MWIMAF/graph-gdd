---
type: mechanic
system: Services
order: 5
status: draft
owner: Weema
links:
  - requires: Lives
  - requires: Event calendar
---

## Purpose
Brings players back for something they care about.

## Rules
1. It tells the player when [[Lives]] are full.
2. It tells the player when an event from the [[Event calendar]] starts or is about to end.

## Tuning values
| Value | Placeholder |
|---|---|
| Most per day | 2 |
| Quiet hours | 21:00 to 09:00 |

## Edge cases
- The game asks for permission only after the player has run out of lives once.
- Each type can be turned off.
