---
title: "OneShot Safe Location & Dial: Where It Is & How to Turn"
description: "Locate the Barrens cliff safe between the ocean and the lookout, and follow the dial interaction step by step without mixing up the code source."
date: 2027-01-01
draft: false
games: ["OneShot"]
categories: ["Guides"]
tags: ["Safe", "Barrens", "How-to"]
author: "85ES"
cover: /images/screenshots/oneshot-shot-04.webp
coverAlt: "Dark green OneShot maze of square blocks with glowing green orbs and a small figure near the centre"
imageCredit: "Screenshot via Steam storefront (OneShot / OneShot: World Machine Edition, Future Cat Games / KOMODO)"
lastVerified: 2026-12-30
uniqueInfo: "The safe sits on the Barrens cliff between the ocean and the lookout, and its dial is turned with the arrow controls rather than typed; the six digits come from DOCUMENT.oneshot.txt, not ONESHOT_password images."
platform: "PC (Windows)"
---

Finding the Barrens safe is straightforward once you know which side of the map to walk; the confusion usually starts at the dial. The safe is a metal box on the **cliff east of the quarry, between the ocean and the lookout**, and it opens by rotating three or more numbered wheels to the six digits written in `DOCUMENT.oneshot.txt`.

{{< figure src="/images/screenshots/oneshot-shot-04.webp" alt="Dark green OneShot maze of square blocks with glowing green orbs and a small figure near the centre" caption="Blocky walls and green orbs in a dark chamber; Solstice reuses familiar rooms with new routes and puzzles." >}}

## Walking to the cliff

From the Barrens quarry area, follow the coast toward the lookout rather than heading inland to the factory. The safe stands on the cliff edge where the ocean and the lookout line up. Community walkthroughs describe it as "east of the quarry, between the ocean and the lookout" — a deliberately visual landmark, since the area has few signs. If you reach the mining entrance or the boat dock, you have walked past the cliff spur.

The world machine drops the external document hint when Niko examines the safe, so inspecting it once even before you have the code is useful: it creates `DOCUMENT.oneshot.txt` in Documents and confirms that you are at the right object.

## Turning the dial

{{< figure src="/images/screenshots/oneshot-shot-12.webp" alt="Red-lit OneShot hall with a row of green glowing pods along the left and a small figure near red machinery" caption="Green glowing pods line the left side of a red-lit hall while a small figure stands beside the machinery." >}}

The interaction is a dial, not a keyboard prompt. Select the safe, then use the left and right controls to shift the active wheel and the up and down controls to change its digit. Match the six digits in order from the document, then confirm. There is no partial credit for matching the first three digits, and an incorrect confirm simply resets the attempt without penalty — you do not lose the Gas Mask or lock the safe permanently.

**Common dial mistakes:**

1. Reading the digits backwards from the text file. Match the order printed in the code line.
2. Turning the wheel when a different wheel is highlighted. Move the active position first, then change the number.
3. Typing `SOLSTICE` into the safe. The four `ONESHOT_password` images belong to the computer and doors, not this numeric lock; see [OneShot SOLSTICE Password: Where to Enter It in NG+](/guides/oneshot/solstice-password/) for the distinction.

## What you get for the effort

Inside the safe is the **Gas Mask**, which lets Niko push past the hazardous stretch beyond the cliff, and in NG+ the route also ties the safe to the Strange Journal clue. That makes this a required stop rather than an optional side chest. If the document itself looks suspiciously short in NG+, that is expected — [OneShot Safe Code: DOCUMENT.oneshot.txt & How to Open It](/guides/oneshot/safe-code/) explains the first-run versus NG+ note formats.

Later, the Solstice route adds a different kind of environmental interaction at the mine entrance: standing on a clover and inspecting the Glowing Journal. [OneShot Minecart Guide: Glowing Journal & Missed It Fix](/guides/oneshot/minecart-guide/) covers that trigger and what happens if you leave Barrens without taking the cart.

## FAQ

**Can I open the safe before reading the document?**
Only if you guess a six-digit random number. Inspecting the safe first is what surfaces the document hint.

**Is the safe in Glen or Refuge too?**
The documented numeric safe puzzle is the one on the Barrens cliff.

**What if my dial will not move?**
Check that the safe is selected and that you are using the directional controls to change wheel positions and digits separately.

## Landmarks around the cliff

Barrens is built around a few clearly separated zones: the docks, the outpost and factory, the lookout, the quarry and the mine entrance. The safe stands on the outer cliff between the ocean and the lookout, east of the quarry. If you are following the coast from the outpost, keep the water on one side and watch for a narrow rocky spur rather than a building. The mine entrance and the boat dock are both further along, so reaching either one means you have overshot the safe.

## How the dial feedback works

The safe does not give a per-digit hint. You set all six digits in order and confirm once; a wrong combination simply leaves the box shut. That makes careful reading more reliable than trial and error. Change the active wheel position first with the horizontal controls, then adjust that wheel's digit with the vertical controls. Count the number of wheels shown before you begin so you do not leave the first or last digit at its default value.

## Combining this stop with the rest of Barrens

Most players handle the cliff safe in the same sweep as the crowbar, camera and lens errands. Collecting those tools first means that once the safe yields the Gas Mask, you can continue through the hazardous area without backtracking to the outpost. The NG+ document hint is short, so if you want the reasoning behind the truncated letter format, see the safe-code guide linked above before you leave the cliff.

*Source note (verified 30 December 2026): cliff landmark, dial interaction and safe contents from the Steam community Solstice walkthrough and OneShot wiki puzzle reference, cross-checked 30 December 2026; official game framing from the Steam storefront (app 420530). In-game prompts take precedence on any platform-specific build.*
