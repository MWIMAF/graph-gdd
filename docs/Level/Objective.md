---
type: mechanic
system: Level
order: 2
status: draft
owner: Weema
links:
  - triggers: Level result
---

## Purpose
Tells the player what to aim for.

## Rules
1. A level has 1 to 3 goals, such as "clear 30 red tiles".
2. Each [[Clear]] updates the count.
3. When every goal is complete, the [[Level result]] is checked.

## Tuning values
| Value | Placeholder |
|---|---|
| Goals per level | 1 to 3 |

## Edge cases
- Counts stop at the target and never go past it.
- Tiles cleared by any cause count, including boosters.
