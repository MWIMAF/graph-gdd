---
type: mechanic
system: Monetisation
order: 3
status: draft
owner: Weema
links:
  - requires: Level result
  - triggers: Purchase
---

## Purpose
Lets players collect value by playing, then decide if they want it.

## Rules
1. Each win adds coins to the piggy bank, decided by the [[Level result]].
2. These coins can't be used until the player opens it with a [[Purchase]].

## Tuning values
| Value | Placeholder |
|---|---|
| Coins per win | 40 |
| Full at | 2000 |

## Edge cases
- When it is full, it stops filling and says so.
- It is always clear that opening it costs real money.
