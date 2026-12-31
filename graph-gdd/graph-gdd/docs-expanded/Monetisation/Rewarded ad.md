---
type: mechanic
system: Monetisation
order: 4
status: draft
owner: Weema
links:
  - triggers: Reward
  - requires: Player segment
---

## Purpose
Gives players who don't pay a way to get a little more.

## Rules
1. The player chooses to watch an ad and gets a small [[Reward]].
2. The [[Player segment]] decides who sees the button.

## Tuning values
| Value | Placeholder |
|---|---|
| Most per day | 5 |

## Edge cases
- If no ad is ready, the button is hidden.
- Closing the ad early gives nothing, and the player is told before.
