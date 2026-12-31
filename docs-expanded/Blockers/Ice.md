---
type: mechanic
system: Blockers
order: 3
status: draft
owner: Weema
links:
  - requires: Blocker
  - limits: Swap
---

## Purpose
Makes a tile useful but stuck.

## Rules
1. It is a [[Blocker]] that covers one tile.
2. The tile can't move, so a [[Swap]] with it is refused.
3. The tile can still be part of a match. That match removes one layer instead of the tile.

## Tuning values
| Value | Placeholder |
|---|---|
| Layers | 1 to 2 |

## Edge cases
- A clear next to the ice does nothing. The tile inside must be matched, or hit by a special effect.
