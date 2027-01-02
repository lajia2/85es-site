---
title: "OneShot Solstice Puzzles: Key Solutions and Chapter Order"
description: "A chapter-ordered index of OneShot Solstice puzzles: the starting computer, cliff safe, clover minecart, Residence Tracker and elevator film."
date: 2027-01-02
draft: false
games: ["OneShot"]
categories: ["Guides"]
tags: ["Solstice", "Puzzles", "Walkthrough"]
author: "85ES"
cover: /images/screenshots/oneshot-shot-12.webp
coverAlt: "Red-lit OneShot hall with a row of green glowing pods along the left and a small figure near red machinery"
imageCredit: "Screenshot via Steam storefront (OneShot / OneShot: World Machine Edition, Future Cat Games / KOMODO)"
lastVerified: 2026-12-30
uniqueInfo: "Groups every Solstice puzzle into four solution families (external files, window exposure, clover summon, observed room layout) and lists them in Barrens → Deep Mines → Glen → Refuge order with links to the dedicated step pages."
platform: "PC (Windows)"
---

Solstice puzzles are less about reflexes and more about noticing which lock belongs to which kind of clue. This page is the chapter-ordered index: it tells you what each puzzle unlocks and which dedicated guide to open when you need the full steps.

{{< figure src="/images/screenshots/oneshot-shot-04.webp" alt="Dark green OneShot maze of square blocks with glowing green orbs and a small figure near the centre" caption="Blocky walls and green orbs in a dark chamber; Solstice reuses familiar rooms with new routes and puzzles." >}}

## Four clue families

Every major Solstice lock falls into one of four patterns:

| Family | Where the answer lives | Examples |
|---|---|---|
| External files | Your own Documents folder | `ONESHOT_password1~4.png` → `SOLSTICE`; `DOCUMENT.oneshot.txt` → six-digit safe code |
| Window / meta interaction | Moving or inspecting outside the game window | TV remote on the window (week one), Weird Film exposure → `63014` |
| Clover summon | Standing on a specific tile and inspecting an item | Glowing Journal on the clover → minecart |
| Observed layout | Something Niko sees in another room | Residential District → Residence Tracker |

When a code "does not work", the usual cause is applying the wrong family to a lock — typing `SOLSTICE` into the numeric safe, or hunting for a document when the answer is a clover tile. Separating the families first saves a lot of backtracking.

## Chapter order

**Start.** Enter `SOLSTICE` at the starting computer. Confirm the NG+ state by checking for the Strange Journal in the inventory. The four image files and the three `SOLSTICE` door uses are in [OneShot SOLSTICE Password: Where to Enter It in NG+](/guides/oneshot/solstice-password/).

**Barrens.** Press the metal bar into a crowbar at the outpost factory, take the camera and lens, and inspect the cliff safe for the six-digit code in `DOCUMENT.oneshot.txt`. The safe gives the Gas Mask; [OneShot Safe Location & Dial: Where It Is & How to Turn](/guides/oneshot/safe-location-dial/) covers the dial.

**Deep Mines.** Stand on the clover at the mine entrance with the Glowing Journal to summon the minecart, then speak with Prototype. His memory request leads to the Residential District layout and the Residence Tracker backup terminal, covered in [OneShot Residence Tracker: How to Arrange the Room Layout](/guides/oneshot/residence-tracker/).

{{< figure src="/images/screenshots/oneshot-shot-12.webp" alt="Red-lit OneShot hall with a row of green glowing pods along the left and a small figure near red machinery" caption="Green glowing pods line the left side of a red-lit hall while a small figure stands beside the machinery." >}}

**Glen.** Meet Cedric near the cemetery with a charged battery and the music box. The battery chain and the generator-sparing branch are in [OneShot NG+ Battery: Charged Battery Steps for Cedric](/guides/oneshot/ng-plus-battery/).

**Refuge.** `SOLSTICE` opens the metal door to the lift and the Countdown Room door. Exposing the Weird Film reveals `63014` for the elevator security system; every code is compared side by side in [OneShot Random Passwords: PC, Safe and Elevator Codes](/guides/oneshot/random-passwords/).

## What not to confuse

The safety-system light test in Refuge's factory uses a **random** target configuration each time, so no written solution string exists. The switch on the right shows how many lights are correct, and pulling it ten times resets the target. Treat that as a deduction puzzle, not a code to copy.

## FAQ

**Is there one master password for Solstice?**
No. `SOLSTICE` opens the computer and the two Solstice doors; the safe and elevator use different numeric codes.

**What happens if I skip the minecart?**
You can sleep in the Countdown Room bed to reset an NG+ loop that already left Barrens, described in [OneShot Solstice Reset: Save File & Clock Room Bed](/guides/oneshot/solstice-reset/).

**Are the puzzles identical in World Machine Edition?**
The puzzle logic and codes are part of the shared story; the mock OS changes how some files and menus are presented.

## How to tell a Solstice lock from a base-game lock

Several rooms in the base game gain a new Solstice solution. The mine entrance becomes a clover-and-journal summon instead of a dead end; the Countdown Room door accepts `SOLSTICE` directly; the Residential District becomes a clue source for the Residence Tracker. In each case, the room itself looks familiar, so the safest habit is to re-examine anything that was blocked or inert during a first playthrough once you are in NG+.

## Two codes that never mix

Players sometimes try to enter `SOLSTICE` into the numeric cliff safe or the elevator, or try the six-digit safe code at the starting computer. The formats alone separate them: the safe wants six digits from `DOCUMENT.oneshot.txt`, the elevator wants five digits from the exposed Weird Film (`63014`), and the NG+ computer and Solstice doors want eight letters from the four `ONESHOT_password` images. Matching the input format to the lock cuts out most wasted attempts.

## Random elements that have no written answer

Not every Solstice-adjacent puzzle has a fixed solution. The starting computer code in a first run is random, the cliff-safe number is random per save, and Refuge's factory security light test generates a random target configuration. For the light test, use the right-hand switch to see how many lights are correct and deduce the rest; pulling that switch ten times resets the arrangement. Any guide claiming a universal numeric answer for those three is describing someone else's save.

*Source note (verified 30 December 2026): puzzle families, chapter order and Refuge light-test behaviour from the OneShot wiki puzzle reference and Steam community Solstice walkthrough, checked 30 December 2026; official release and store details from Steam (app 420530). In-game prompts take precedence.*
