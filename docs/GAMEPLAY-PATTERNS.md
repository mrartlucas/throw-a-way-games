# Throw A Way Games Gameplay Patterns

## Purpose

This document defines reusable interaction patterns for the Throw A Way Games series. Individual titles can change theme, scoring, art, pacing, sound, and win conditions, but should reuse familiar player mechanics whenever that makes the game easier to learn.

Core design principle:

> **Reuse mechanics. Change the fantasy.**

A player who understands one Throw A Way Games title should recognize the cabinet's control language in another title even when the game itself is completely different.

## 1. Universal player language

Prefer these shared conventions unless a game has a strong reason to differ:

- P1 Blue, P2 Red, P3 Green, P4 Yellow.
- Main 128×128 screen is gameplay-first.
- Lower 64×32 screen handles support information, prompts, warnings, event animations, and temporary control challenges.
- `A` is the preferred select / advance / primary contextual action.
- `B` is the preferred back / cancel / secondary contextual action.
- `THROW READY` is the standard live-throw cue where a throw-ready state is useful.
- One physical dart placement counts at most once until removal/re-arm.
- Do not force pre-throw controls into games that are meant to be direct aim-and-shoot experiences.

## 2. Dart-removal interaction window

Physical dart removal is part of the cabinet rhythm and may be used intentionally instead of treated as dead time.

A game may temporarily assign buttons to a short secondary challenge or recovery action while the player is already expected to remove darts, provided that:

1. The temporary controls are clearly shown on the lower screen.
2. The game does not accidentally accept removed/retained dart evidence as a delayed throw.
3. The temporary action does not permanently change the series-wide meanings of `A`, `B`, and directional buttons outside that state.
4. Completing or skipping the interaction returns cleanly to normal dart play.
5. The main gameplay state remains readable while the lower screen communicates the temporary action.

Examples include building and locking a meter, emergency recovery, bonus timing, or other short cabinet interactions.

## 3. Lower-screen interactive challenge pattern

The lower 64×32 screen may temporarily become an interactive mini-challenge instead of a passive HUD.

Recommended structure:

- Enter a clearly labeled temporary state such as `BONUS`, `EMERGENCY`, or a game-specific callout.
- Show the required button actions directly on the lower screen.
- Keep the challenge short and readable.
- If a meter is used, success should depend on a visible target zone rather than hidden timing.
- A failed lock/timing attempt may reset the challenge while the game clock or danger state continues if that is part of the intended risk.
- Successful completion may buy time, grant a bonus, change game state, or provide recovery, but should not silently rewrite unrelated gameplay state.

This pattern is reusable across themes. The visual fantasy can be a plunger, power gauge, carnival strength test, repair action, boost, or anything else appropriate to the title.

## 4. Reusable gameplay engine families

### Target engine

For direct aim-and-shoot and gallery games.

Reusable target properties can include:

- position and hit region
- stationary, horizontal, vertical, path, pop-up, or formation movement
- lifetime / despawn behavior
- point value
- hit reaction
- one-hit remove behavior
- bonus / penalty state
- growth, split, or transformation state

Typical loop:

`spawn/state → movement → semantic dart hit → resolve target → score/state change → continue`

### Board-state engine

For games where the full playfield persists and changes based on prior hits.

Examples include Bingo, HORSE-style shot matching, Hangman, Poker, Blackjack, Battleship, and similar strategy/challenge games.

Typical loop:

`show player board/state → assign target or action → player throws → resolve → persist state → next turn`

Board-state games may support human players, AI players, or mixed human/AI seats when appropriate.

### Pinball / event-table engine

For persistent tables where dart hits trigger table events rather than simply removing targets.

Typical loop:

`persistent table → hit zone → table event → chained state/score effects → updated table`

Pinball-style games may reuse target-hit detection, but should keep their event/state logic separate from simple gallery scoring.

## 5. Reusable multiplayer patterns

### Race

Each player progresses through the same ordered objective independently. A successful hit advances that player; a miss leaves them on the current objective for a later turn. First player to complete the sequence wins.

### Match-my-shot / HORSE pattern

One player establishes a target by dart placement. Another player must reproduce that target/location under the game-specific tolerance rule. This can be used literally for HORSE or rethemed as cleanup, defense, copying, repair, or other versus mechanics.

### Parallel-run VS

Players play equivalent solo-style rounds separately. Compare score, survival time, completion, accuracy, or another shared metric to determine the round winner.

### Team / co-op

Players share a board, threat, timer, or objective. Team modes may introduce larger or more complex states that would be impractical with a single player's limited darts.

## 6. AI-player rule

Games that naturally use opponents or turn-based board state should be designed so AI seats can use the same game-state interface as human seats where practical.

AI behavior should choose legal targets/actions through game logic rather than bypassing scoring or state rules. Difficulty should primarily come from decision quality, hit probability, timing, or risk tolerance, not from hidden rule advantages.

## 7. Hidden and bonus games

A hidden/bonus game inside another title should be implemented as a self-contained mode that reuses platform input, displays, player identity, and shared runtime services without forcing the host game's sport-specific scoring or physics into the bonus game.

This allows a small bonus game to later grow into a larger standalone or sequel experience without entangling the host title's core systems.

## 8. Presentation and humor

Shared mechanics should feel familiar, but each title should keep its own fantasy and personality.

- Event callouts and jokes may reinforce the theme.
- Humor should appear at meaningful gameplay moments rather than constantly covering the playfield.
- Critical status such as score, danger, current target, turn, and required action must remain readable even when a joke/callout is playing.
- The lower screen is the preferred home for short reaction lines and event animation when the main screen needs to stay aimable.

## 9. THROW READY interstitial pattern

Unless a game explicitly needs a different presentation, `THROW READY` should behave like a fighting-game round callout rather than a permanent waiting screen.

- After a throw resolves, keep the current gameplay state visible so the player can read target changes, knocked-down objects, combo opportunities, and the next strategic shot.
- While waiting for the next throw, alternate the lower screen between the current gameplay-state view and `THROW READY`.
- Continue alternating until the next valid dart throw begins.
- The effect should feel like a quick `ROUND 1 / FIGHT!` readiness cue, not a loading screen or blocking state.
- Games may override this only when continuous target motion, timing, or another mechanic makes the alternation inappropriate.

## 10. Universal combo and bonus audio placeholder

Until final themed audio is authored, all Throw A Way Games titles use the **Throw a Strike 100-Pin bonus sound package** as the universal placeholder language for exciting combo and bonus events.

Use that placeholder package for events such as:

- combos and streaks
- pattern completions
- multipliers
- special chains
- row / board clears
- jackpots and jackpot-like awards
- bonus targets
- high-value bonus triggers
- other celebratory gameplay events

The presentation should feel exciting and arcade-forward, with the same slot-machine-like payoff energy established by 100-Pin. Individual games can later replace the placeholder sounds with themed audio without changing their scoring or combo logic.

The base/core game in a family can keep its combo rules simple and readable; more experimental machines in that family may build wilder bonus systems on top of the same shared presentation language.
