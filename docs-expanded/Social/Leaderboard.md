---
type: mechanic
system: Social
order: 5
status: draft
owner: Weema
links:
  - requires: Player profile
---

## Purpose
Shows a ranking in a way that feels fair.

## Rules
1. It ranks a small group, not the whole world.
2. Each row shows the [[Player profile]], the place and the score.
3. The player's own row is always visible.

## Tuning values
| Value | Placeholder |
|---|---|
| Update time | 60 s |

## Edge cases
- Equal scores share a place. The one who got there first is listed first.
- With no connection, the last known list is shown with its time.
