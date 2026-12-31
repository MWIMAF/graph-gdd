---
type: mechanic
system: Special tiles
order: 4
status: draft
owner: Weema
links:
  - requires: Special tile
  - requires: Objective
---

## Purpose
Reaches the last awkward tile, so a level doesn't end on bad luck.

## Rules
1. It is a [[Special tile]] that clears the 4 tiles next to it, then flies to one target.
2. The target is something the [[Objective]] still needs.
3. If nothing is needed, it picks a random tile.

## Tuning values
| Value | Placeholder |
|---|---|
| Cells cleared at take-off | 4 |

## Edge cases
- Two propellers in the same step must pick different targets when they can.
- If the target is gone on arrival, it picks a new one.
