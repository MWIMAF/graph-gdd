---
type: mechanic
system: Services
order: 2
status: draft
owner: Weema
links:
  - modifies: Level difficulty
  - modifies: Shop
---

## Purpose
Changes numbers without a new version.

## Rules
1. The game loads a list of values at the start.
2. It can change [[Level difficulty]] settings and what the [[Shop]] sells.
3. Tests give different groups different values.

## Tuning values
| Value | Placeholder |
|---|---|
| Longest wait at the start | 3 s |

## Edge cases
- With no connection, the last loaded values are used, then the ones inside the app.
- A value never changes during a level.
