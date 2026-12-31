---
type: mechanic
system: Live events
order: 1
status: draft
owner: Weema
links:
  - unlocks: Season pass
  - unlocks: Lightning race
  - unlocks: Treasure hunt
  - unlocks: Team tournament
  - requires: Remote config
---

## Purpose
Keeps the game fresh without a new version.

## Rules
1. It opens and closes events at set times: [[Season pass]], [[Lightning race]], [[Treasure hunt]] and [[Team tournament]].
2. Times and settings come from [[Remote config]].
3. Every event tells the player how long is left.

## Tuning values
| Value | Placeholder |
|---|---|
| Most events at once | 3 |

## Edge cases
- If an event ends while the player is in a level, that level still counts.
- Rewards that were earned but not taken are given when the event closes.
