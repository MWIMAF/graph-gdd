---
type: mechanic
system: Level
order: 3
status: draft
owner: Weema
links:
  - triggers: Win bonus
  - triggers: Continue offer
  - creates: Stars
  - consumes: Lives
  - modifies: Win streak
  - modifies: Level map
  - triggers: Save
---

## Purpose
Ends the level fairly, and tells the rest of the game what happened.

## Rules
1. It is checked only when the board has settled.
2. If the [[Objective]] is complete, the player wins. The [[Win bonus]] plays and the player gets [[Stars]].
3. If not, and the [[Move limit]] is 0, the [[Continue offer]] appears. If the player refuses, they lose.
4. A loss takes one of the player's [[Lives]].
5. Both results change the [[Win streak]] and are written to the [[Save]].
6. A win opens the next level on the [[Level map]].

## Edge cases
- If the last move completes the goal, the player wins. Winning is always checked first.
- Quitting after the first move counts as a loss. Quitting before it costs nothing.
- If the app is closed during a level, it counts as a loss at the next start.
