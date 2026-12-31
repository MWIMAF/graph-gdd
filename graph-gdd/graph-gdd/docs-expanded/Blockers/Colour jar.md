---
type: mechanic
system: Blockers
order: 7
status: draft
owner: Weema
links:
  - requires: Blocker
  - requires: Match
---

## Purpose
Turns a colour into a small goal of its own.

## Rules
1. It is a [[Blocker]] that shows one colour.
2. It takes a hit only when a [[Match]] of that colour is next to it.
3. When it is full, it opens and clears the 8 cells around it.

## Tuning values
| Value | Placeholder |
|---|---|
| Hits to fill | 3 |

## Edge cases
- A special effect on the jar counts as one hit.
- The level must always spawn the colour of every closed jar.
