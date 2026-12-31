---
type: overview
status: draft
owner: Weema
---

A sample match-3 game, used to test the graph GDD format. All numbers are placeholders.

## Game
- **Platform:** mobile, portrait
- **Description:** swap neighbouring tiles to make matches and finish the level goal before moves run out.

## Pillars
- **Easy to read:** the player can always tell why tiles cleared.
- **Small plan, big payoff:** one good move can set off a chain.
- **Close finishes:** levels should often end with few moves left.

## Core loop
1. Play a level by making a [[Swap]].
2. Complete the [[Objective]] before the [[Move limit]] runs out.
3. Earn [[Coins]] from the [[Level result]].
4. Spend them on a [[Booster]] for a harder level.

## Systems
- [[Board]]: what happens to tiles
- [[Level]]: how a level is won or lost
- [[Economy]]: what the player earns and spends
