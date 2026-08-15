# Throw A Way Games

Master development hub and shared platform framework for the **Throw A Way Games** series of Dartsnut / PixelDarts arcade games.

This repository owns the rules and reusable platform code that every game should inherit instead of reimplementing independently.

## Shared platform locks

- Full RGB888 framebuffer: **128×160**
- Main gameplay screen: **128×128** at `x=0..127, y=0..127`
- Lower physical screen: **64×32** at `x=0..63, y=128..159`
- Unused lower-right framebuffer region remains black unless cabinet testing proves another valid use
- Shared semantic dart handling: one physical placement counts once, repeated coordinates are ignored until physical removal, and changed active coordinates may represent a fresh throw even when the SDK reports a blocked normal hit
- Player colors: P1 Blue, P2 Red, P3 Green, P4 Yellow
- Main screen is gameplay-first; lower screen owns setup, prompts, status, score support, game-specific secondary animation, and short contextual control challenges when appropriate
- Shared player-language principle: **Reuse mechanics. Change the fantasy.**

## Shared documentation

- [`docs/PLATFORM-CONTRACT.md`](docs/PLATFORM-CONTRACT.md) — hardware/runtime, framebuffer, screen responsibilities, semantic dart behavior, controls, and loading rules
- [`docs/GAMEPLAY-PATTERNS.md`](docs/GAMEPLAY-PATTERNS.md) — reusable target, board-state, pinball, multiplayer, AI, hidden-game, and dart-removal interaction patterns

## Series repositories

- `throw-a-strike`
- `throw-a-ball`
- `throw-a-bag`
- `throw-a-shoe`
- `throw-a-dart`

Each game should feel unmistakably part of the same series while keeping sport-specific scoring, presentation, sound, animation, and bonus systems.
