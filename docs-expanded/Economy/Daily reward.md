---
type: mechanic
system: Economy
order: 6
status: draft
owner: Weema
links:
  - triggers: Reward
---

## Purpose
A small reason to come back each day.

## Rules
1. The first visit of the day gives the next [[Reward]] in a 7 day line.
2. After day 7 it starts again.

## Tuning values
| Value | Placeholder |
|---|---|
| Days in the line | 7 |

## Edge cases
- Missing a day doesn't reset the line. The player continues where they stopped.
- A new day starts at midnight in the player's own time zone.

## Open questions
- Should travelling between time zones be able to skip a day?
