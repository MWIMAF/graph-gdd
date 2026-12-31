---
type: mechanic
system: Board
order: 3
status: draft
owner: Weema
links:
  - triggers: Refill
  - modifies: Objective
---

## Purpose
Removes tiles and reports what was removed.

## Rules
1. All marked tiles are removed together.
2. A [[Special tile]] that is cleared fires its effect and marks more tiles.
3. Marking repeats until no new tiles are added.
4. The removed tiles are counted towards the [[Objective]].
5. Then [[Refill]] starts.

## Tuning values
| Value | Placeholder |
|---|---|
| Clear time | 0.25 s |

## Edge cases
- A tile marked twice in one step is removed and counted once.
- A special tile created by this match is not removed in the same step.
