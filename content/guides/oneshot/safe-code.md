---
title: "OneShot Safe Code: DOCUMENT.oneshot.txt & How to Open It"
description: "Where to find the six-digit safe code in DOCUMENT.oneshot.txt, why the NG+ note is shorter, and what the Barrens cliff safe gives Niko in the Solstice route."
date: 2026-12-31
draft: false
games: ["OneShot"]
categories: ["Guides"]
tags: ["Safe", "Passwords", "Barrens"]
author: "85ES"
cover: /images/screenshots/oneshot-shot-13.webp
coverAlt: "Dark teal OneShot scene with a small figure beside a barrel, square blue pillars and a red object on the ground"
imageCredit: "Screenshot via Steam storefront (OneShot / OneShot: World Machine Edition, Future Cat Games / KOMODO)"
lastVerified: 2026-12-30
uniqueInfo: "The six-digit safe code is generated per save inside DOCUMENT.oneshot.txt; in NG+ the letter is stripped down to a single direct code line, and the cliff safe yields the Gas Mask and Strange Journal."
platform: "PC (Windows)"
---

The metal safe on the Barrens cliff is locked by a **six-digit number that is different in every save**. The number is written in `DOCUMENT.oneshot.txt`, a file the World Machine creates in your Documents folder. There is no universal code to copy from a guide.

{{< figure src="/images/screenshots/oneshot-shot-13.webp" alt="Dark teal OneShot scene with a small figure beside a barrel, square blue pillars and a red object on the ground" caption="A barrel, square blue pillars and a red object on the ground frame a small figure in a dark teal chamber." >}}

## Finding the file and reading the code

When Niko reaches the cliff safe, the game points the player outside the window to a text document. Open `DOCUMENT.oneshot.txt` in Documents and search for the line that states the code. In a first playthrough the file is a long, heavily scrambled letter from the Author, with the six digits tucked near the end. In a Solstice / NG+ loop the same file is reduced to a short practical note that reads roughly "you need the code: [six digits]" along with a hint about a metal safe east of the quarry, between the ocean and the lookout.

That difference matters because many players assume the NG+ document failed to generate correctly. A short note is the intended NG+ version. The number itself is still random per save, verified against the OneShot wiki puzzle listing and the Steam community Solstice walkthrough on 30 December 2026.

## What the safe actually contains

Opening the cliff safe is not optional trivia. It supplies the **Gas Mask** needed for the area beyond and, in the NG+ route, the **Strange Journal** entry that helps confirm the loop state. In the base game, the mask is the key item that lets Niko continue past the hazardous stretch; skipping the safe means hitting a wall later and backtracking through Barrens.

{{< figure src="/images/screenshots/oneshot-shot-01.webp" alt="Dark green OneShot scene with twisted branches around a small glowing yellow figure" caption="Twisted dark branches surround a small glowing figure; several Solstice areas hide their route behind an unassuming visual detail." >}}

## Why the code is rejected

- **You copied someone else's number.** Six digits are generated for your save, so a screenshot from a walkthrough will almost never match.
- **You opened the wrong file.** `DOCUMENT.oneshot.txt` is the safe note; `ONESHOT_password1~4.png` are the four images that spell `SOLSTICE` for the computer and doors. They are unrelated locks.
- **You are reading the scrambled letter as a code.** Ignore the corrupted prose and look for the explicit bracketed six-digit code line.

If the dial itself is the problem rather than the number, the step-by-step interaction is in [OneShot Safe Location & Dial: Where It Is & How to Turn](/guides/oneshot/safe-location-dial/). If you want every code in one place, [OneShot Random Passwords: PC, Safe and Elevator Codes](/guides/oneshot/random-passwords/) puts the safe beside the PC and elevator locks.

## FAQ

**Is the safe code always six digits?**
Yes, community puzzle references record a six-digit numeric code for the Barrens cliff safe in the Steam remake.

**Does the code change if I reset the run?**
A fresh save generates its own number; read the current `DOCUMENT.oneshot.txt` after any reset.

**Can I brute-force the dial?**
That would require trying up to a million combinations. Reading the document is the intended route.

## Reading the first-run letter versus the NG+ note

The first-playthrough version of `DOCUMENT.oneshot.txt` is written as a long, corrupted letter with heavy formatting in the middle. Players who skim it often miss the clear code line at the bottom. In NG+, the same file is trimmed almost to a single instruction: a mention of a metal safe east of the quarry, between the ocean and the lookout, followed by the six digits in brackets. Both formats are intentional, and both contain the same kind of per-save random number.

## Why the safe is part of the main route

Skipping the cliff safe looks tempting if the dial feels fiddly, but the Gas Mask inside is required for the stretch beyond the cliff. Continuing without it leads to a hard stop and a long walk back through Barrens. In NG+ the safe also connects to the Strange Journal clue, which helps confirm the loop state before you commit to the mine entrance. Treat the safe as a mandatory stop in the first half of Barrens rather than a side chest.

## Keeping the code available

The document is created when Niko examines the safe, so if you accidentally close or delete it, walk back to the safe and inspect it again to regenerate the hint. Do not overwrite the file with a text editor while the game is running; read it in a viewer and copy the six digits onto paper or into a separate note. If you reset the run later, the code changes, so discard any note from the previous loop.## Checking the localisation

Localised releases may translate the framing of `DOCUMENT.oneshot.txt` while keeping the six numeric digits intact. Match the bracketed number rather than any translated flavour text, and confirm that you are reading the document belonging to the current save. A code copied from a screenshot or from a previous loop will not match the cliff dial.

*Source note (verified 30 December 2026): DOCUMENT.oneshot.txt wording, per-save six-digit randomness and NG+ abridgement from the OneShot wiki puzzle reference; safe contents from the Steam community Solstice walkthrough. Verified 30 December 2026; in-game text takes precedence.*
