---
type: mechanic
system: Services
order: 1
status: draft
owner: Weema
---

## Purpose
The player never loses progress.

## Rules
1. The game is saved on the phone at once, and on the server when there is a connection.
2. It is written after every [[Level result]], [[Reward]] and [[Purchase]].

## Tuning values
| Value | Placeholder |
|---|---|
| Tries to reach the server | every 30 s |

## Edge cases
- If phone and server differ, the one with the higher level wins. The player is asked if it isn't clear.
- Bought items are always taken from the server.
