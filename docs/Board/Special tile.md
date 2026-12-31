---
type: mechanic
system: Board
order: 5
status: draft
owner: Weema
links:
  - modifies: Clear
---

## Purpose
Rewards bigger matches with a stronger tile.

## Rules
1. It is created by a [[Match]] in one of the shapes below, or by a [[Booster]].
2. When it is cleared, it adds more tiles to [[Clear]].

| Made by | Tile | Effect |
|---|---|---|
| Line of 4 | Rocket | Clears its row or column |
| L or T shape | Bomb | Clears a 3 by 3 area |
| Line of 5 | Rainbow | Clears one colour |

## Edge cases
- It appears on the tile the player moved. In a cascade, it appears in the middle of the line.
- If a match fits two rows of the table, the lower row wins.
- A rainbow hit by another special tile clears a random colour that is on the board.

## Open questions
- Does a rocket follow the direction of the swap or of the match?
