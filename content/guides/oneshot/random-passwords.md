---
title: "OneShot Random Passwords: PC, Safe and Elevator Codes"
description: "A single table of every OneShot code across the first run and Solstice: the random PC number, SOLSTICE, the six-digit safe code and the 63014 elevator film trick."
date: 2026-12-31
draft: false
games: ["OneShot"]
categories: ["Guides"]
tags: ["Passwords", "Codes", "Solstice"]
author: "85ES"
cover: /images/screenshots/oneshot-shot-07.webp
coverAlt: "Red-lit OneShot room lined with blue glowing monitor screens and a small figure standing between them"
imageCredit: "Screenshot via Steam storefront (OneShot / OneShot: World Machine Edition, Future Cat Games / KOMODO)"
lastVerified: 2026-12-30
uniqueInfo: "One table separating the random first-run PC code, the fixed NG+ word SOLSTICE, the per-save six-digit DOCUMENT.oneshot.txt safe code and the exposed-film 63014 elevator code."
platform: "PC (Windows)"
---

OneShot places codes in two different worlds: inside the game and on your own desktop. This page separates every code you can meet across the base game and Solstice so you can tell at a glance which file or interaction produces which number.

{{< figure src="/images/screenshots/oneshot-shot-03.webp" alt="Red-lit OneShot room with a glowing white wall panel above a small figure standing on tiered red platforms" caption="A glowing white panel sits high on the wall of a red-lit room, with a small figure on the lower tiered platforms." >}}

## The complete code map

| Lock | Run | Code or source | Fixed or random |
|---|---|---|---|
| Starting computer | First playthrough | Hold the TV remote, inspect the window | Random digits each playthrough |
| Starting computer | NG+ / Solstice | `SOLSTICE` from `ONESHOT_password1~4.png` | Fixed |
| Barrens cliff safe | Both | Six digits written in `DOCUMENT.oneshot.txt` | Random per save |
| Refuge metal door / Countdown Room door | Solstice | `SOLSTICE` | Fixed |
| Refuge elevator security | Both | `63014`, revealed by exposing the Weird Film | Fixed |

The single most useful distinction here is **fixed versus random**. Two articles online may quote different numbers for the same lock and both be correct, because the starting PC number and the safe code are generated for your run. Never copy another player's six-digit safe code from a screenshot; open your own `DOCUMENT.oneshot.txt`.

## Why the elevator code is not a file

After the elevator buttons are repaired, the lift asks for a security code instead of accepting a button press. The clue is a **Weird Film** found in the Countdown Room computer area. View the film, then drag the game window partly outside the display area of your monitor so the picture is "exposed" to the outside world. The image reveals `63014`. The wiki also records an in-game alternative: let Lamplighter try every code from `00000` upward, which takes many in-game hours.

{{< figure src="/images/screenshots/oneshot-shot-09.webp" alt="Dark red OneShot scene showing a small figure near a red mechanical console on the right" caption="A small figure approaches a red mechanical console in a dim red room." >}}

## The safe code lives in a shortened note in NG+

The Barrens cliff safe wants six digits. In a first run, `DOCUMENT.oneshot.txt` contains a long, corrupted-looking letter with the code buried near the end. In Solstice, that note is dramatically shortened to a direct line giving the code. Players who memorised the first-run wording often assume the NG+ note is broken because it looks so sparse — it is not. Read the six digits from the short version and use them on the cliff dial.

For the physical side of that puzzle — where the safe is located and how to align the dial — see [OneShot Safe Location & Dial: Where It Is & How to Turn](/guides/oneshot/safe-location-dial/). For the note itself and what the safe contains, see [OneShot Safe Code: DOCUMENT.oneshot.txt & How to Open It](/guides/oneshot/safe-code/).

## Sorting out the two `SOLSTICE` doors

`SOLSTICE` is not a general master code. It does not open the Barrens safe and it does not satisfy the elevator. It does open the starting computer in NG+, the locked metal door in Refuge on the Solstice route, and the Countdown Room door on that route. The full reasoning and the file-finding steps are in [OneShot SOLSTICE Password: Where to Enter It in NG+](/guides/oneshot/solstice-password/).

## FAQ

**Can I reuse the first-run PC number in NG+?**
No. NG+ replaces the random number with the fixed word `SOLSTICE`.

**Where is `DOCUMENT.oneshot.txt`?**
In your Documents folder alongside the `ONESHOT_password` images, created by the World Machine's hint system.

**Does the 63014 elevator trick work on World Machine Edition?**
The puzzle and code are part of the game story shared by the Steam releases; interface framing differs in the mock OS edition.

## Which document belongs to which lock

Two files appear in Documents during a Solstice run, and each belongs to a different puzzle family. `DOCUMENT.oneshot.txt` is a text note that carries the six-digit numeric code for the Barrens cliff safe. The four `ONESHOT_password1~4.png` images together spell the fixed word `SOLSTICE` for the starting computer, the Refuge metal door and the Countdown Room door. A third clue is not a file at all: the Weird Film is an in-game item whose picture must be exposed by moving the game window, yielding `63014` for the elevator.

## Why screenshots of codes mislead new players

Searching for an image of a OneShot code often returns a walkthrough screenshot showing a different number than the one on your screen. That is not a version bug. Both the first-run PC code and the cliff-safe code are generated per playthrough, so two players can open the same safe with two different six-digit numbers. Copying a fixed string like `SOLSTICE` or `63014` is safe because those are scripted constants; copying a random number is not.

## Order of discovery in a normal loop

You will usually meet the random PC code in the opening room, the six-digit safe code in Barrens, the fixed word again at the Refuge metal door, and the elevator code after repairing the lift buttons. The Countdown Room door is a Solstice-route addition that reuses the same fixed word. Keeping this discovery order in mind makes it obvious which hint the game is pointing at when a new lock appears, and prevents wasting time trying the elevator film on the cliff safe.

*Source note (verified 30 December 2026): random-vs-fixed code distinctions, Weird Film exposure and the shortened NG+ document from the OneShot wiki puzzle reference and Steam community Solstice guide, cross-checked 30 December 2026. Random codes are generated per save; always use the files created by your own installation.*
