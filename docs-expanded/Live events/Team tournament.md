---
type: mechanic
system: Live events
order: 5
status: draft
owner: Weema
links:
  - requires: Team
  - requires: Level result
  - requires: Leaderboard
  - triggers: Reward
---

## Purpose
Gives a team a goal to reach together.

## Rules
1. Every win by a member adds points to the [[Team]], decided by the [[Level result]].
2. Teams of a similar size compete on a [[Leaderboard]].
3. All members who added points get the [[Reward]].

## Tuning values
| Value | Placeholder |
|---|---|
| Length | 3 days |
| Teams in a group | 20 |

## Edge cases
- Points stay with the team if a member leaves.
- A player who joins during the event can help, but must add points to get the reward.
