---
type: mechanic
system: Level
order: 4
status: draft
owner: Weema
links:
  - consumes: Move limit
  - creates: Coins
  - creates: Rocket
---

## Purpose
Makes a good win feel great and pays for saved moves.

## Rules
1. It starts when the [[Level result]] is a win.
2. Each move left in the [[Move limit]] turns a random tile into a [[Rocket]].
3. All special tiles then fire, until none are left.
4. The player gets a fixed amount of [[Coins]], plus some for each rocket.

## Tuning values
| Value | Placeholder |
|---|---|
| Coins for a win | 50 |
| Coins per move left | 5 |

## Edge cases
- The player can skip the animation. The coins are the same.
- Coins are worked out before the animation, so closing the app loses nothing.
