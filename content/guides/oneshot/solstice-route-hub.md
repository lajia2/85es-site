---
title: "OneShot Solstice: How to Start NG+ and Complete the Route"
description: "How to start OneShot Solstice: finish a run, delete the progress file or use the Clock Room bed, then follow the Barrens to Refuge route and the lock points."
date: 2027-01-02
draft: false
games: ["OneShot"]
categories: ["Guides"]
tags: ["Solstice", "New Game Plus", "Route"]
author: "85ES"
cover: /images/screenshots/oneshot-shot-00.webp
coverAlt: "OneShot pixel-art scene showing a small lit figure standing before a dark blue building with square windows"
imageCredit: "Screenshot via Steam storefront (OneShot / OneShot: World Machine Edition, Future Cat Games / KOMODO)"
lastVerified: 2026-12-30
uniqueInfo: "Two separate entry checks (Strange Journal in the inventory; delete save_progress.oneshot or sleep in the Clock Room bed), a Barrens to Glen to Refuge chapter table, and the exact point where the Solstice route locks."
platform: "PC (Windows)"
---

**To start OneShot Solstice, finish one full run, begin a New Game Plus loop, and reach the Barrens.** The reliable confirmation is that Niko wakes up with the **Strange Journal** in the inventory. From there the route runs Barrens → Deep Mines → Glen → Refuge, and the Solstice branch locks once you enter the mines and speak with Prototype.

{{< figure src="/images/screenshots/oneshot-shot-00.webp" alt="OneShot pixel-art scene showing a small lit figure standing before a dark blue building with square windows" caption="A dark blue exterior with a tiny lit figure in front of a windowed building — the game's pixel art carries most of its environmental storytelling." >}}

## Two ways into a fresh loop

Older walkthroughs often say simply "delete your save," but there are two distinct situations, and mixing them up is what sends most players back to the title screen by mistake.

| Situation | What to do | How you know it worked |
|---|---|---|
| You finished the base game and want NG+ from scratch | Remove `save_progress.oneshot` from the OneShot documents folder, then start a new game | Niko wakes holding the Strange Journal; the starting computer now asks for a different password |
| You are already in NG+ and rode the boat out of Barrens | Make Niko sleep in the bed in the Countdown Room (often called the Clock Room) to reset the loop | The run restarts at the opening room while keeping the NG+ state |

The official Steam store page states that closing the game window is safe and simply saves progress, so you do not need to force-quit the process to create a reset. Everything that follows is community-documented route knowledge, checked on 30 December 2026; always trust what the game shows on your own installation if a file path differs.

## Chapter order at a glance

Solstice is not a separate menu option. It is a set of extra rooms and events attached to a New Game Plus playthrough, unlocked when the player follows the glowing journal instead of the ordinary boat route.

1. **Start and the computer:** read the four `ONESHOT_password1~4.png` files in Documents to spell `SOLSTICE`, then open the starting computer.
2. **Barrens:** collect the metal bar and crowbar, use the Glowing Journal on the clover at the mine entrance to summon the minecart, and speak with Prototype in the deep mines.
3. **Deep Mines:** complete the Residence Tracker layout and restore the memory disk backup at the right-hand terminal.
4. **Glen and Cedric:** bring a charged battery and the music box so Cedric can repair the flying machine.
5. **Refuge:** use `SOLSTICE` again on the locked doors, and expose the Weird Film to obtain the elevator code `63014` if you take the standard security-route solution.

{{< figure src="/images/screenshots/oneshot-shot-15.webp" alt="OneShot: World Machine Edition window showing a dark blue building scene framed by purple OS panels" caption="World Machine Edition wraps the same dark blue building scene inside a purple mock-OS frame." >}}

## The two lock points you cannot undo casually

**Entering the mines.** Standing on the three-leaf clover with the Glowing Journal summons the minecart. Taking it and talking to Prototype commits the run to Solstice. If you want to replay the base-game ending first, do not board the minecart yet.

**Leaving Barrens by boat.** Taking the boat out of Barrens without clearing the mine route means the Solstice opportunities in that area are missed for that loop. The Clock Room bed exists precisely for this case: sleep there to rewind the run back to a usable NG+ state, rather than deleting every file and losing your achievement progress.

## Where to go next

Start with the exact password locations in [OneShot SOLSTICE Password: Where to Enter It in NG+](/guides/oneshot/solstice-password/) before you touch the starting computer. If you are stuck on the mine entrance, [OneShot Minecart Guide: Glowing Journal & Missed It Fix](/guides/oneshot/minecart-guide/) covers the clover trigger and the recovery rule. For the wider ending picture, see **OneShot Endings Explained: Sun vs Home & Solstice True End**.

## Frequently asked questions

**Can I start Solstice without beating the base game first?**
No. The extra password files, the Strange Journal and the glowing journal behaviour all depend on the New Game Plus flag set by completing a run.

**Does Solstice overwrite my normal ending?**
It adds a route on top of NG+ rather than erasing the base endings. You can still reach the Sun or Home conclusion in a normal loop before committing to the mines.

**Is the World Machine Edition route the same?**
Yes. The Solstice chapter is part of the story in both Steam releases; the edition differences are presentation and OS framing, described in **OneShot World Machine Edition vs Original: Which to Buy**.

## Reading the signs that a loop is in NG+

Three small details confirm that the game has registered a New Game Plus state before you invest time in Barrens errands. First, the Strange Journal sits in Niko's inventory on waking, replacing the ordinary journal of a first run. Second, the starting computer asks for letters rather than the random digits produced by the remote-and-window trick. Third, the journal starts to glow once you reach the mine district. If any of these is missing, you are probably still in a first-run save; the file-reset steps above explain how to move into a clean NG+ loop.

## Practical route checklist

- Confirm the Strange Journal in the inventory before leaving the opening room.
- Read the four `ONESHOT_password` files and enter `SOLSTICE` at the starting computer.
- In Barrens, pick up the crowbar, camera and lens before heading to the cliff safe.
- Inspect the cliff safe to generate `DOCUMENT.oneshot.txt`, then read your own six-digit code.
- Stand on the clover at the mine entrance and use the Glowing Journal; do not board the boat out of Barrens if Solstice is your goal.
- Speak with Prototype in the Deep Mines only when you are ready for the route to lock.
- Prepare the charged battery and music box for Cedric in Glen.
- Use `SOLSTICE` on the Refuge metal door and Countdown Room door; expose the Weird Film for `63014` if you take the elevator security route.

Keeping this order avoids the single most common frustration: doing every Barrens errand correctly but sailing away before the clover trigger, then having to spend a reset bed or a file deletion to get back.

## Guides in this cluster

## Solstice code guide

- [OneShot SOLSTICE Password: Where to Enter It in NG+](/guides/oneshot/solstice-password/) — the four `ONESHOT_password` image files and every door that takes `SOLSTICE`.

## Codes and the Barrens safe

- [OneShot Random Passwords: PC, Safe and Elevator Codes](/guides/oneshot/random-passwords/) — fixed versus random codes across both loops.
- [OneShot Safe Code: DOCUMENT.oneshot.txt & How to Open It](/guides/oneshot/safe-code/) — six-digit safe note and its NG+ abridgement.
- [OneShot Safe Location & Dial: Where It Is & How to Turn](/guides/oneshot/safe-location-dial/) — cliff landmark and dial operation.

## Minecart, battery and reset

- [OneShot Minecart Guide: Glowing Journal & Missed It Fix](/guides/oneshot/minecart-guide/) — clover summon and the boat-departure recovery rule.
- [OneShot NG+ Battery: Charged Battery Steps for Cedric](/guides/oneshot/ng-plus-battery/) — Lens and charging chain, plus the generator-sparing branch.
- [OneShot Solstice Reset: Save File & Clock Room Bed](/guides/oneshot/solstice-reset/) — file deletion versus the Countdown Room bed.

## Deep Mines and puzzle order

- [OneShot Proto: Find the Deep Mines Robot in Solstice](/guides/oneshot/proto-deep-mines/) — reaching Prototype and the route lock.
- [OneShot Residence Tracker: How to Arrange the Room Layout](/guides/oneshot/residence-tracker/) — district layout clue and backup terminal.
- [OneShot Solstice Puzzles: Key Solutions and Chapter Order](/guides/oneshot/solstice-puzzles/) — chapter-ordered puzzle index.

*Source note (verified 30 December 2026): official platform, release date and save-on-window-close behaviour from the Steam storefront (app 420530); NG+ entry check, chapter order, password files, minecart and reset bed from the Solstice Steam community walkthrough and OneShot wiki puzzle pages, cross-checked 30 December 2026. In-game text takes precedence where a localised edition differs.*
