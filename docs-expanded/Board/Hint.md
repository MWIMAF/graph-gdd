---
type: mechanic
system: Board
order: 8
status: draft
owner: Weema
links:
  - requires: Match
---

## Purpose
Helps a player who is stuck, without playing for them.

## Rules
1. It appears after the player has done nothing for a while.
2. It shows one swap that makes a [[Match]], and prefers the one that clears the most tiles.
3. Any touch hides it and restarts the wait.

## Tuning values
| Value | Placeholder |
|---|---|
| Wait before a hint | 5 s |

## Edge cases
- It never appears while tiles are moving or a window is open.

## Open questions
- Should hard levels wait longer?
