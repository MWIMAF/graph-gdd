---
type: mechanic
system: Special tiles
order: 6
status: draft
owner: Weema
links:
  - requires: Rocket
  - requires: Bomb
  - requires: Propeller
  - requires: Rainbow
  - modifies: Clear
---

## Purpose
A big moment for planning ahead. It has its own page because it has its own rules.

## Rules
1. It starts when a [[Swap]] joins two special tiles.
2. Both tiles are used up. The effect below replaces their normal effects in [[Clear]].

| Pair | Effect |
|---|---|
| [[Rocket]] + rocket | Clears one row and one column |
| Rocket + bomb | Clears 3 rows and 3 columns |
| [[Bomb]] + bomb | Clears a 9 by 9 area |
| [[Propeller]] + propeller | Sends out 3 propellers |
| Propeller + rocket or bomb | Carries that effect to the target |
| [[Rainbow]] + any other | Turns one colour into that tile, then fires them all |
| Rainbow + rainbow | Clears the whole board |

## Edge cases
- The centre is the cell the player swapped into.
- Other special tiles inside the area fire as normal.
