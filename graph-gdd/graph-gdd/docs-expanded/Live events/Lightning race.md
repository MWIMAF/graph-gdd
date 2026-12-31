---
type: mechanic
system: Live events
order: 3
status: draft
owner: Weema
links:
  - requires: Level result
  - requires: Leaderboard
  - triggers: Reward
---

## Purpose
A short, exciting race.

## Rules
1. The player races a small group to win a set number of levels first.
2. Only first tries that win count, see [[Level result]].
3. Places are shown on a [[Leaderboard]]. The first three get a [[Reward]].

## Tuning values
| Value | Placeholder |
|---|---|
| Players in a group | 50 |
| Wins needed | 10 |
| Length | 24 h |

## Edge cases
- If two players finish at the same time, the server's time decides.
- A group with too few players starts anyway after a short wait.
