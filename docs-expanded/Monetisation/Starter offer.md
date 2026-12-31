---
type: mechanic
system: Monetisation
order: 2
status: draft
owner: Weema
links:
  - triggers: Purchase
  - requires: Player segment
---

## Purpose
A good first deal for a new player.

## Rules
1. It is shown once, to the right [[Player segment]].
2. It sells coins and boosters for a low price through a [[Purchase]].

## Tuning values
| Value | Placeholder |
|---|---|
| Price | 1.99 |
| Time it stays | 48 h |

## Edge cases
- The time shown is real. The offer doesn't come back after it ends.
- It never interrupts a level.
