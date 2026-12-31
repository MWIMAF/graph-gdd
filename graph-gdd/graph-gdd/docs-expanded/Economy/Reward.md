---
type: mechanic
system: Economy
order: 4
status: draft
owner: Weema
links:
  - creates: Coins
  - creates: Lives
  - creates: Booster inventory
  - triggers: Save
---

## Purpose
One shared way to give things to the player, so every feature gives them safely.

## Rules
1. A reward is a list of items: [[Coins]], [[Lives]] or boosters for the [[Booster inventory]].
2. Everything is added first and written to the [[Save]]. Then the animation plays.
3. Every reward has a source name, so reports show where it came from.

## Edge cases
- The same reward must never be given twice, even if the connection drops.
- Items of the same type in one list are shown as one.
