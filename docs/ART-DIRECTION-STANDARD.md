# Throw A Way Games Art Direction Standard

## Purpose

This document locks the shared **graphic style, marquee language, playfield-art workflow, and edit discipline** for the Throw A Way Games series.

The goal is a recognizable series without forcing every game to look identical. Shared structure creates the family resemblance; each game earns its own fantasy, title treatment, characters, environment, humor, and action.

## 1. Core visual principle

**Reuse the presentation language. Change the fantasy.**

Every game should feel like a real physical arcade/carnival attraction that could have existed as its own dedicated machine.

- Main art is colorful, bold, readable, playful, and high-energy.
- Themes are specific. Avoid generic reskins when a stronger world can be built.
- Humor is welcome when it comes from the action itself.
- Art may be exaggerated and cinematic, but the game mechanic must still read immediately.
- At 128×128, silhouette, hierarchy, and target readability matter more than tiny decorative detail.

## 2. Individual game art is theme-first

The overall machine/family presentation may use shared carnival, game-show, marquee-light, or cabinet DNA.

**Individual games do not inherit a generic game-show marquee.** Their marquee and playfield art are dedicated to the game's own theme.

Examples of the intended separation:

- A family menu can look like one shared arcade attraction.
- A specific game such as Bug Splats, Mug Drop, Pitch Perfect, Rum Run, or Poop Plop should immediately look like its own world.

## 3. Playfield standard

The playfield is functional art first.

- Native target: **128×128** main screen.
- Preserve generous target size and forgiving hit areas.
- Keep important targets visually separated.
- Score values, target stands, shelves, hoops, bowls, toilets, barrels, etc. should be placed so gameplay is understandable at a glance.
- The title and score displays may live in the upper area when appropriate, but they must not crowd the actual aimable field.
- Background detail supports the fantasy without obscuring target silhouettes.
- If a machine uses rows/columns, spacing must be deliberate and repeatable.

## 4. Marquee standard: box art, not a screenshot

A marquee is **1:1 dedicated key art** for the individual game.

It should feel closer to classic arcade/video-game box art than a literal screenshot of the playfield.

### Required qualities

- **1:1 composition**.
- Huge, readable game title using the same title identity as the playfield or a clearly related treatment.
- Cinematic action from the game's world.
- Strong foreground / midground / background separation.
- Extreme perspective, forced perspective, Dutch angles, close-ups, and oversized action are encouraged when they make the concept more exciting.
- Foreground characters/objects may overlap or partially cover the title to create depth.
- Keep the title visually balanced, usually closer to the middle or upper-middle rather than pinned too high.
- The image must still read when reduced to 128×128.

### Do not

- Recreate the 3×3 playfield layout unless that is intentionally the marquee concept.
- Include score plaques, score counters, target grids, shelves, or cabinet framing by default.
- Turn every marquee into the same template.
- Reuse unrelated visual elements from the previous game.

## 5. Marquee energy reference

The preferred energy is **arcade-cover spectacle**: one instantly understandable gag or action pushed harder than reality.

Useful examples from current development:

- **Pitch Perfect:** extreme goalie close-up, oversized soccer ball smashing into the face, crowd exploding behind the action.
- **Blacktop Bounce:** dramatic basketball dunk / Hang Time-style sports-cover energy.
- **Mug Drop:** Tapper-like bartender action, matching game mugs sliding off the bar, beer suds acting as motion trails, strong camera angle.
- **Fish in a Barrel:** high-impact deep-sea fishing, salty Quint-like fisherman on *The Orca*, fish barrels on the boat, shark attacking from a dramatic side profile.
- **Bug Splats:** hippie/VW-style van on a road trip, bugs in danger, colorful splats covering the van like action painting.
- **Poop Plop:** public-restroom catastrophe, plumber straining with a plunger while neighboring stalls erupt in toilet geysers.
- **Rum Run:** stormy pirate action, barrels, ship chaos, cannons, lightning, exaggerated adventure framing.
- **Jungle Ball:** runaway coconut/boulder energy, monkeys and jungle danger, pushed beyond a safe/static jungle illustration.

These are examples of the **energy level**, not templates to copy literally.

## 6. Creative-license rule

When developing a marquee, do not stop at the most obvious literal interpretation.

Ask: **What is the ridiculous movie poster hidden inside this game?**

The answer should still preserve the game's core objects, palette, title identity, and fantasy, but it can invent a bigger action scene around them.

## 7. Approved-image edit discipline

Once the user says an image/design is working, treat it as a locked composition.

For revisions:

- Change **only** what was requested.
- Preserve camera, title placement, character identity, spacing, object count, score plaques, target positions, cabinet framing, and palette unless the request explicitly changes them.
- Do not regenerate the scene from scratch when the request is a small adjustment.
- Do not silently substitute a different approved image.
- Do not mix instructions from an earlier game into the current one.

The safest mental model is: **edit the pixels, not the concept.**

## 8. Prompt hygiene / game reset rule

Every time development moves to a new game, clear the previous game's visual nouns before prompting.

Example:

`POOP PLOP only — no fishing, no boats, no sharks, no barrels.`

A clean prompt should establish:

1. active game only,
2. source image/design to preserve,
3. exact requested change,
4. explicit elements that must stay unchanged,
5. elements from the previous game that must not carry over.

This prevents concept contamination and wasted generations.

## 9. Alternate-state / two-frame animation rule

Many Throw A Way Games machines use simple, readable state swaps instead of complex animation.

The preferred model is:

**Frame A: target intact / alive / active**  
**Frame B: result revealed in the exact same target location**

The cabinet, shelves, score stands, target centers, spacing, and background remain fixed.

### Current examples

- **Bug Splats:** happy bug target sits on clear acrylic shelf. When hit, the bug disappears and a larger matching-color splat is revealed directly behind/in the same target location. Comic dead-bug details may be embedded in the splat.
- **Balloon Pop:** intact balloon swaps to a popped skin/explosion state in the same footprint. Gold, black/bomb, or special balloons must preserve the original balloon center, size, and spacing.
- **Coconut Bash:** monkey target swaps to a clearly stunned/knocked-out pose while remaining isolated in its own target position and point stand.
- **Fish Bowl Splash:** fish population changes inside the same bowl; smashed-state art keeps the bowl centers and score plaques fixed while broken glass and water communicate the result.

This is both an art rule and a production rule: **state art should be swappable without moving the gameplay geometry.**

## 10. Color and special-target variants

When making alternate target skins such as gold, black/bomb, bonus, danger, or jackpot targets:

- Preserve the exact target footprint.
- Preserve the target center.
- Preserve the score plaque and surrounding spacing.
- Recolor or redesign the target itself without expanding the row/column geometry.
- A special effect may sit inside the silhouette or slightly overlap it, but should not force neighboring targets to move.

## 11. Title treatment

The title is part of the game's identity.

- Match the playfield title treatment whenever possible.
- Keep spelling exact.
- Preserve distinctive color splits, drips, cracks, wood, metal, neon, paint, or theme-specific lettering.
- For marquee art, the title may become more dimensional and cinematic while remaining unmistakably the same logo.
- Do not replace a proven title treatment with unrelated typography during a minor edit.

## 12. Art workflow

Preferred development order for each game:

1. **Talk through the concept first.**
2. Lock the core fantasy and gameplay read.
3. Build/approve the base playfield.
4. Build alternate target/result states with exact positional continuity.
5. Create the marquee as separate cinematic box art.
6. Make small surgical revisions without concept drift.
7. Only after the art direction is stable, create extra variants or animation frames.

## 13. Series consistency vs. game individuality

Series consistency should come from:

- 128×128 main-screen discipline,
- 64×32 lower-screen UI language,
- player colors,
- THROW READY presentation,
- readable target hierarchy,
- bold arcade typography,
- strong event/bonus presentation,
- cabinet-quality polish.

It should **not** come from giving every game the same marquee layout, same background, same characters, or same generic carnival skin.

## 14. Throw a Dart handoff rule

Throw a Dart should inherit this document before new final art is built.

For the current Throw a Dart development phase:

- mechanics may stay as temporary scaffolding until target behavior and cabinet flow are proven,
- once a stage mechanic is approved, its final stage art should receive its own dedicated theme and target language,
- marquee/key art should be developed separately from the gameplay board,
- approved geometry should remain stable while art skins evolve.
