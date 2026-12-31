---
type: mechanic
system: Blockers
order: 4
status: draft
owner: Weema
links:
  - requires: Blocker
---

## Purpose
Makes the player use the whole board, not just the easy parts.

## Rules
1. It is a [[Blocker]] that lies under a tile and doesn't stop it moving.
2. It loses a layer when the tile on top is cleared.

## Tuning values
| Value | Placeholder |
|---|---|
| Layers | 1 to 2 |

## Edge cases
- A clear next to it does nothing.
- Grass under another blocker can't be hit until that blocker is gone.
