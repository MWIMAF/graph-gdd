---
type: mechanic
system: Services
order: 4
status: draft
owner: Weema
links:
  - requires: Analytics
---

## Purpose
Groups players, so offers fit them.

## Rules
1. It sorts players with [[Analytics]] data, such as days played and past purchases.
2. A player is in exactly one segment, and it is checked once a day.

| Segment | Rule |
|---|---|
| New | Less than 7 days |
| Regular | 7 days or more, never paid |
| Supporter | Has paid at least once |

## Edge cases
- A player who doesn't agree to data use is always in "Regular".
- It never changes how hard the levels are.
