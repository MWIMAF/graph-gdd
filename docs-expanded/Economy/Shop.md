---
type: mechanic
system: Economy
order: 7
status: draft
owner: Weema
links:
  - consumes: Coins
  - creates: Booster inventory
  - triggers: Purchase
---

## Purpose
One place to get more of something.

## Rules
1. Boosters are bought with [[Coins]] and go to the [[Booster inventory]].
2. Coin packs are bought with real money through a [[Purchase]].
3. When it was opened from another window, it returns there after buying.

## Tuning values
| Value | Placeholder |
|---|---|
| Booster price | 300 to 800 |

## Edge cases
- Prices always come from the store of the phone, in the local currency.
- If prices can't load, coin packs are hidden and boosters still work.
