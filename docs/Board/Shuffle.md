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
1. It starts after [[Refill]] when no swap can make a match.
2. Tiles change places until at least one move is possible.
3. The new board must not already contain a [[Match]].
4. It costs no moves.

## Tuning values
| Value | Placeholder |
|---|---|
| Tries before new tiles are dealt | 20 |

## Edge cases
- Special tiles keep their type.
- If all tries fail, normal tiles are replaced with new ones.
