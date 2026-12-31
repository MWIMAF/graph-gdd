---
type: mechanic
system: Board
order: 7
status: draft
owner: Weema
links:
  - requires: Match
---

## Purpose
Prevents a dead board.

## Rules
1. It starts when no swap on the board is valid.
2. Normal tiles change places until at least one move is possible.
3. The new board must not already contain a [[Match]].
4. It costs no moves.

## Tuning values
| Value | Placeholder |
|---|---|
| Tries before new tiles are dealt | 20 |

## Edge cases
- Special tiles and blockers stay where they are.
- If all tries fail, normal tiles are replaced with new ones.
