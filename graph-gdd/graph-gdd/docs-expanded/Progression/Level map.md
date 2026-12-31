---
type: mechanic
system: Progression
order: 1
status: draft
owner: Weema
links:
  - requires: Level difficulty
  - triggers: Feature unlock
---

## Purpose
Shows where the player is and what comes next.

## Rules
1. Levels are played in order. A win opens the next one, see [[Level result]].
2. The next level shows its [[Level difficulty]] before the player starts.
3. Reaching a level can start a [[Feature unlock]].
4. Starting a level needs one of the player's [[Lives]].

## Tuning values
| Value | Placeholder |
|---|---|
| Levels at launch | 500 |
| New levels every 2 weeks | 50 |

## Edge cases
- After the last level, the player gets a daily set of bonus levels until new ones arrive.
