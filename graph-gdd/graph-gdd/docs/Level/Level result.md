---
type: mechanic
system: Level
order: 3
status: draft
owner: Weema
links:
  - creates: Coins
---

## Purpose
Ends the level fairly.

## Rules
1. It is checked only when the board has settled.
2. If the [[Objective]] is complete, the player wins.
3. If not, and the [[Move limit]] is 0, the player loses.
4. A win gives [[Coins]].

## Edge cases
- If the last move completes the goal, the player wins. Winning is always checked first.
- If the player quits, it counts as a loss.
