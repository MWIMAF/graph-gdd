---
type: mechanic
system: Boosters
order: 1
status: draft
owner: Weema
---

## Purpose
One place that knows how many of each booster the player has.

## Rules
1. It keeps a count for each booster type.
2. Using a booster takes 1. Rewards and the [[Shop]] add to it.
3. Some rewards give a booster free for a limited time. The count doesn't go down during that time.

## Tuning values
| Value | Placeholder |
|---|---|
| Most of one type | 999 |

## Edge cases
- If a timed booster runs out during a level, it stays free until that level ends.
- If the count is 0, tapping the booster opens the shop.
