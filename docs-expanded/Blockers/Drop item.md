---
type: mechanic
system: Blockers
order: 8
status: draft
owner: Weema
links:
  - requires: Refill
  - modifies: Objective
---

## Purpose
A different kind of goal. The player clears a path instead of clearing tiles.

## Rules
1. It moves down with [[Refill]] like a tile, but can't be matched or destroyed.
2. When it lands on an exit cell, it leaves the board and counts towards the [[Objective]].

## Tuning values
| Value | Placeholder |
|---|---|
| Items on the board at once | 1 to 3 |

## Edge cases
- Special effects pass over it.
- The player can swap it if the other tile makes a match.
