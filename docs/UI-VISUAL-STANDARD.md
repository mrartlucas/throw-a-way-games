# Throw A Way Games UI / Visual Standard

## Purpose

This document locks the reusable menu, lower-screen typography, spacing, player-selection, THROW READY, and combo-callout presentation language for the Throw A Way Games series.

The goal is consistency without forcing every game to use identical themed art.

**Cabinet-proven update — August 20, 2026:** lower-screen helper spacing, player selector geometry, menu chevrons, and the three-flash THROW READY cue below are universal series rules unless a game explicitly documents an exception.

## 1. Pixel UI foundation

- Lower screen is native **64×32**.
- Use hard pixel edges only. No antialiasing, blur, or soft scaling.
- Shared compact alphabet is a **3×5 pixel glyph** family.
- Normal small text uses `1×1` glyph pixels.
- Large focal text normally keeps the same glyph shapes and scales vertically or at `2×` rather than changing typeface.
- Standard character advance is **4 px**.
- **Do not default helper/action text to 3 px advance.** Use 4 px whenever the text fits.
- Long menu labels or helpers may tighten to **3 px advance only when measured width would otherwise overflow or collide**.
- Readability wins over decorative typography.

## 2. Standard lower-screen menu bands

Use three stable vertical zones so screens feel related across titles:

- **Header band:** starts around `y=2`.
- **Focal selection band:** starts around `y=11`.
- **Helper/action band:** starts around `y=25–26`.

A thin 1 px border may frame the 64×32 display.

Default series color roles:

- border / category header: purple or game-equivalent accent
- main selected value: white
- active navigation / helper text: cyan
- selected / locked / bonus emphasis: yellow
- player identity: P1 Blue, P2 Red, P3 Green, P4 Yellow

Themes may recolor secondary art, but the hierarchy should stay obvious.

## 3. Menu header and selected value

Standard setup/menu screen:

- small category/header centered near `y=2`
- selected machine/mode/style centered near `y=11`
- focal selected value uses the tall Strike-style treatment when appropriate, typically `sy=2`
- keep safe left/right margins
- if a selected label is too wide for 58 px at normal 4 px advance, tighten character advance to 3 px before reducing glyph size

Do not allow long names to turn into unreadable mush. A short approved display name may be used when necessary.

## 4. Selector arrows

Horizontally selectable values use the same compact **3×5 chevrons** across the series.

Reference placement on 64×32:

- left chevron begins around `x=2, y=14`
- right chevron begins around `x=59, y=14`
- selected value remains centered between them
- arrows are navigation cues, not part of the title text

Use the full five-pixel diagonal chevron, not a three-dot approximation.

Left chevron:

```text
..#
.#.
#..
.#.
..#
```

Right chevron:

```text
#..
.#.
..#
.#.
#..
```

Keep the arrows small enough that long names still have breathing room. New games should copy this geometry rather than inventing a new arrow style.

## 5. Player-select screen

Player select uses the established Throw a Strike / Throw a Ball cabinet layout:

- `PLAYERS` centered near `y=2`
- player numbers `1 2 3 4` across the screen
- reference x positions: **8, 23, 38, 53**
- numbers begin near **`y=11`** and use the taller `sy=2` treatment
- selected player number is yellow; unselected numbers are white
- selected-player marker is a **small yellow upward-pointing arrow** directly beneath the selected number
- reference marker: tip around `y=22`, 3-pixel base around `y=23`
- the arrow points **up toward the selected number**, never down
- bottom helper remains centered or evenly distributed near `y=25–26`

Do not replace this with `< 1 >`, a vertical list, oversized player cards, or a downward marker unless a game explicitly needs another layout.

## 6. Bottom helper/action spacing

The bottom row must never look compressed or have characters touching simply to save space.

For two simultaneous actions such as `A NEXT` and `B BACK`:

- `A` command anchors toward the left, around `x=3`
- `B` command anchors toward the right edge with a similar outer margin
- both sit on the same baseline near `y=25–26`
- **default character advance is 4 px**
- use 3 px advance only after checking that 4 px would create an actual overlap or overflow
- shorten an approved display phrase before crushing legibility when practical

For a single action, center it.

Examples:

- one action: centered `A NEXT`
- two actions: left `A NEXT`, right `B BACK`
- player start: left `A START`, right `B BACK`

This spacing rule applies to menus, setup, gameplay helpers, Game Over choices, and future titles unless explicitly overridden.

## 7. Gameplay player badge

When a gameplay lower screen needs a persistent player identifier:

- show `P1`, `P2`, `P3`, or `P4` in that player's series color
- default position is **top-left**, starting near `x=2, y=2`
- do not let the badge collide with the central focal callout

## 8. THROW READY presentation — UNIVERSAL LOCK

`THROW READY` is not a repeating status label. It is the cabinet's equivalent of a fighting-game **ROUND 1 / FIGHT** cue.

Reference 64×32 treatment:

- `THROW` centered around `y=6`
- `READY` centered around `y=18`
- both use the same 3×5 glyph family at approximately **2× horizontal and 2× vertical scale**
- `THROW` may use yellow emphasis
- `READY` may use cyan emphasis
- player/setup lock information may remain compact in a corner when needed

### Required timing

When a throw becomes playable:

1. Show `THROW READY`.
2. Blink it **exactly 3 times**.
3. After the third blink, remove it.
4. Leave it off while the player aims/waits.
5. After the next valid throw resolves and the following throw becomes playable, restart the same three-blink cue.

**Do not alternate THROW READY forever with the gameplay HUD.** Once the three-blink introduction finishes, the lower screen returns to its normal stable gameplay/status view until the next throw cycle.

Default 30 FPS reference cadence:

- about **6 frames ON**
- about **6 frames OFF**
- repeat for **3 ON flashes**
- total cue roughly **1.2 seconds**

Games running on time-based presentation should target roughly 0.2 seconds ON / 0.2 seconds OFF per blink rather than depending on a specific frame rate.

A player may throw before the visual cue finishes if that game's input rules already allow it. The cue is presentation, not an artificial input lock unless the game explicitly requires one.

## 9. Event and combo callout hierarchy

Throw a Strike establishes the series event rhythm: a resolved result gets its own readable beat, and a triggered combo/bonus follows as a second celebratory beat rather than being piled onto the same frame.

Reference order:

`impact/result → result callout → combo/bonus callout → 3× THROW READY cue → stable gameplay/status`

Examples:

- `STRIKE` first, then `TURKEY` when the third consecutive strike completes the streak
- a normal hit result first, then `DOUBLE SPLAT`, `TRIPLE SPLAT`, pattern bonus, multiplier, jackpot, row clear, or another game-specific bonus

Do not stack multiple large callouts on top of each other. One strong message at a time reads better on a tiny display and makes each reward feel bigger.

If a game has no combo/bonus beat, go from the result callout directly to the three-blink THROW READY cue for the next playable throw.

## 10. Strike reference timing for chained combo events

Throw a Strike uses a **1.5 second result presentation window**. For the third strike that triggers TURKEY, the STRIKE callout occupies the first half of that window and TURKEY takes over for the second half.

This is the preferred default pattern for chained combo events:

- total result/bonus presentation target: about **1.5 seconds**
- primary result first
- combo/bonus takeover roughly halfway through when both need to be shown
- large centered callout gets the visual priority
- score / round / supporting information stays secondary

Individual games may tune timing for readability, but should preserve the two-beat escalation instead of firing everything at once.

## 11. Combo / bonus visual language

When a combo triggers:

- interrupt ordinary helper text briefly
- display the combo name as the dominant centered message
- use yellow or another bright bonus emphasis color
- pair it with the universal temporary combo/bonus audio package
- allow flashing, short pulses, slot-machine-style energy, or game-themed accent animation as long as the text stays readable
- after the bonus beat, proceed into the three-blink THROW READY cue for the next playable throw, then settle on the updated gameplay-state view

For now, all games use the **Throw a Strike 100-Pin bonus sound package** as the universal placeholder audio for combos, streaks, pattern completions, multipliers, special chains, row/board clears, jackpots, and similar high-value events.

## 12. Main-screen rule during lower-screen callouts

The 128×128 main screen remains gameplay-first.

- Do not cover aimable targets with oversized UI unless the event itself requires a main-screen takeover.
- Prefer the lower screen for text-heavy combo/event callouts.
- Main-screen animation may celebrate the same event, but it should not make the next board state impossible to read.
- When the player needs to plan the next shot, preserve or restore the updated playfield during and after the short THROW READY cue.
- After THROW READY's third blink, the main screen and lower gameplay/status display remain stable until another game event occurs.

## 13. Exceptions

A game may intentionally break these rules when its mechanic genuinely needs another layout, but exceptions should be explicit and documented. Do not casually drift menu geometry, font scale, arrow placement, helper spacing, THROW READY timing, or combo timing from title to title.

## 14. Two combo presentation models

Throw A Way Games uses two related combo models. A game should choose the one that matches its depth instead of forcing every bonus system into the same presentation.

### A. Simple chained-event model

Use for games whose core rules should stay immediately readable, such as regulation-style play or a base machine inside a family.

Reference:

`result → one combo callout → updated board`

Examples include STRIKE → TURKEY or a simple DOUBLE / TRIPLE pattern bonus.

The combo can award points, but the presentation is primarily one result followed by one bonus beat.

### B. 100-Pin stacking / cashout model

Use when the game is intentionally built around accumulating many bonus layers and letting the score snowball.

The 100-Pin reference is more robust than the simple event model:

- base scoring continues to accumulate from ordinary play
- completed combo shapes/patterns blink, pay, and clear
- earned combo pieces may be stored as progression state rather than disappearing from the scoring logic
- compatible earned pieces can combine into larger combo structures later
- larger combinations create bigger cashout moments and may consume the component pieces that formed them
- streak bonuses, precision/destruction bonuses, achievements, and other awards may stack on top of the same round
- achievements/bonus conditions may repeat when the game rules allow it
- the end-of-round presentation may aggregate several separate scoring layers before revealing the final ROUND TOTAL

The important experience is **points piling on points**. The player should see the score grow through a sequence of earned layers rather than receive one opaque final number.

## 15. 100-Pin stacked-combo display rhythm

For games using the stacking/cashout model, do not compress every earned award into one tiny callout.

Preferred rhythm:

`base result → combo cashout → next stacked bonus → next stacked bonus → ROUND TOTAL`

Guidelines:

- each meaningful bonus gets a short readable beat
- keep the running score visibly increasing as each layer is added
- small/ordinary bonuses can use compact callouts
- Major / Super-style combo cashouts may take over the full lower screen for a stronger arcade payoff
- use flashing/pulsing and the universal 100-Pin bonus sound family to make each added layer feel like another reel hitting on a slot machine
- escalating awards should sound and look increasingly valuable
- the sequence may last longer than the simple 1.5 second event model when several legitimate bonuses are being cashed out
- do not rush a multi-layer tally so quickly that the player cannot tell why the score jumped

The visual goal is not merely `BONUS +500`. It is a cascade: **earned thing → points added → next earned thing → more points added → final total**.

This stacking model is a reusable series pattern for machines that are meant to get wild with combos, while simpler base games can stay closer to the chained-event model.
