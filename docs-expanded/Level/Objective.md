---
type: mechanic
system: Level
order: 1
status: draft
owner: Weema
links:
  - triggers: Level result
---

## Purpose
Tells the player what to aim for.

## Rules
1. A level has 1 to 3 goals. Each one is a tile colour, a [[Blocker]] or a [[Drop item]], with a count.
2. Each [[Clear]] updates the counts.
3. When every goal is complete, the [[Level result]] is checked.

## Tuning values
| Value | Placeholder |
|---|---|
| Goals per level | 1 to 3 |

## Edge cases
- Counts stop at the target and never go past it.
- If a goal counts all blockers of a type, new ones raise the count.
