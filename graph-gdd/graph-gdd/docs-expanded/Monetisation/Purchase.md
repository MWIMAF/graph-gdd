---
type: mechanic
system: Monetisation
order: 1
status: draft
owner: Weema
links:
  - triggers: Reward
  - requires: Save
---

## Purpose
One safe path for everything bought with real money.

## Rules
1. The store of the phone handles the payment.
2. The server checks the receipt, then gives the [[Reward]].
3. The purchase is written to the [[Save]] before the player sees "thank you".

## Edge cases
- If the app closes during payment, the reward is given at the next start.
- A refund removes what was bought, but never makes a balance negative.
- Purchases by children follow the rules of the store.
