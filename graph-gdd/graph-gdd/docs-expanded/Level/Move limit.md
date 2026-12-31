---
type: mechanic
system: Level
order: 2
status: draft
owner: Weema
links:
  - limits: Swap
  - triggers: Level result
---

## Purpose
Gives every swap a cost, so the player has to plan.

## Rules
1. Each level starts with a set number of moves.
2. A valid [[Swap]] takes 1.
3. At 0, no more swaps are allowed, and the [[Level result]] is checked once the board settles.

## Tuning values
| Value | Placeholder |
|---|---|
| Moves per level | 18 to 35 |
| Low moves warning | 5 left |

## Edge cases
- A cascade costs no extra moves.
