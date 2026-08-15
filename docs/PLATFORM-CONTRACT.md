# Throw A Way Games Platform Contract

## Purpose

This document is the shared hardware/runtime contract for all Throw A Way Games Dartsnut / PixelDarts titles. Individual game repositories may add sport-specific behavior, but they should not redefine these platform rules without an explicit series-level change.

Reusable interaction patterns that sit above this hardware/runtime contract are documented in [`GAMEPLAY-PATTERNS.md`](GAMEPLAY-PATTERNS.md).

## 1. Framebuffer

The cabinet framebuffer is treated as RGB888, 128 pixels wide by 160 pixels tall.

- Full framebuffer: `128 × 160`
- Byte length: `128 × 160 × 3 = 61,440` bytes
- Main screen: `x=0..127`, `y=0..127`
- Lower screen: native `64 × 32`, packed at `x=0..63`, `y=128..159`
- Lower-right packed region `x=64..127`, `y=128..159` stays black unless verified cabinet behavior establishes another supported use

Game manifests should use `[128, 160]` unless a future verified platform change supersedes this contract.

## 2. Screen responsibilities

### Main 128×128

Gameplay-first. Prefer the sport/game world, dart-sensitive targets, and primary action animation. Avoid clutter that competes with aiming.

### Lower 64×32

Shared support layer for:

- game/mode selection
- Arcade / Pro selection when used
- Aim / Power / other pre-throw setup
- THROW READY
- player identity and color
- score / ball / round status
- results and event callouts
- sport-specific secondary animation
- short contextual button challenges during appropriate gameplay states or natural dart-removal windows

The lower screen should feel related across the series without forcing identical artwork or rules.

When the lower screen temporarily becomes an interactive challenge, it must clearly communicate the active controls and return cleanly to normal play. Games must consume/baseline dart evidence during that state so removed or retained darts cannot become delayed gameplay throws.

### Compact selector arrows

Horizontally changeable lower-screen menu values use short left/right arrow cues near the edges of the selectable row.

- Keep the arrows compact so long centered labels such as `PITCH PERFECT` retain maximum usable width.
- Keep the selected value centered between the arrows.
- Prefer the shared condensed/tall series font before shrinking the selected label to an unreadable size.
- The arrows are navigation cues, not part of the selected text.
- Use the shared `A` select/next and `B` back conventions where those actions apply.

## 3. Player colors

- P1: Blue
- P2: Red
- P3: Green
- P4: Yellow

## 4. Dart semantic handling

A raw SDK dart event is not automatically a new game throw.

Series-level behavior:

1. One physical dart placement may create at most one semantic throw.
2. A dart that remains physically active at the same index and coordinate must not repeat-score.
3. The game observes active darts across frames and maintains a baseline keyed by dart index.
4. Physical removal removes that active placement from the baseline and re-arms that dart index for a future throw.
5. Normal `get_dart_hits()` transition evidence is accepted when available.
6. If a normal hit is reported as blocked or omitted but an active dart's coordinate changes from the previous baseline, the changed active coordinate may be treated as the fresh semantic throw.
7. During setup/result/recovery/temporary-control phases, pending dart evidence should be consumed or baselined so it cannot become a delayed score later.
8. After a scored throw, game flow may explicitly wait for physical removal before accepting the next semantic throw.

This model exists because the cabinet can continue reporting a physically inserted dart at the same location until it is removed.

## 5. Buttons

Verified common button names used by the platform layer:

- `btn_a`
- `btn_b`
- `btn_up`
- `btn_right`
- `btn_left`
- `btn_down`
- `btn_home`
- `btn_reserved`

Individual games may assign context-specific meaning, but shared conventions should be preferred where practical. Temporary game states may remap buttons for clearly communicated short challenges, then must return them to their normal contextual meanings.

## 6. Series presentation rule

Every title should share recognizable operating language while remaining tailored to its game.

Examples:

- Throw a Strike: bowling lane, pinfall, bowling score language
- Throw a Ball: skee ramp, rolling ball, tickets, arcade score language
- Throw a Bag: cornhole board/bag language
- Throw a Shoe: horseshoe/ringer language
- Throw a Dart: aim-and-shoot gallery language

Shared structure should come from controls, player colors, screen roles, transitions, and platform behavior, not from cloning one game's art or scoring system into another.

## 7. Universal loading-screen rule

Every Throw A Way Games title should present an intentional loading state as soon as its game code is able to draw. A blank or apparently frozen cabinet should not be the normal startup experience for larger games.

### Dual-screen presentation

- The main `128 × 128` screen should show a large, clearly readable loading presentation.
- The lower `64 × 32` screen should show a matching loading presentation at the same time.
- Use a simple `LOADING...` treatment with a continuous progress bar that visibly moves/fills as startup advances.
- Do not represent loading as a few disconnected grouped blocks or static stage cards when a progress bar is being shown.
- Game logos, character art, and title-specific branding may be added later without changing the runtime rule.
- Both screens should visually agree that the game is loading so the cabinet never appears inactive or broken.

### Runtime behavior

1. Draw the loading presentation before initializing heavier optional systems or loading large game asset groups whenever the runtime permits it.
2. Keep the loading-screen resources extremely small and immediately available. The loader must not depend on the same large assets it is waiting to initialize.
3. Advance the progress bar through real startup work when practical, such as core boot, audio, graphics/assets, game data, and ready state.
4. If exact percentage progress is not available, map deterministic startup work to a smoothly advancing bar rather than displaying a false numeric percentage.
5. Hold a brief `READY` or completed state only if it improves the transition, then move directly into the title/menu flow.
6. Do not require player input to dismiss a normal loading screen.
7. Loading presentation must not accept dart throws as gameplay input. Any dart/button evidence occurring during loading should be ignored or baselined so it cannot become a delayed action after startup.

### Platform limitation

If Dartsnut / PixelDarts spends time loading or mounting the game package before the title's code begins executing, the title cannot draw during that platform-owned pre-launch interval. The universal rule applies from the earliest frame the game itself controls.
