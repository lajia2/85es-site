---
title: "OneShot Solstice Reset: Save File & Clock Room Bed"
description: "Two ways to reset a OneShot Solstice run: delete save_progress.oneshot for a fresh NG+ loop, or sleep in the Countdown Room bed to recover a loop that left Barrens."
date: 2027-01-01
draft: false
games: ["OneShot"]
categories: ["Guides"]
tags: ["Solstice", "Save", "Reset"]
author: "85ES"
cover: /images/screenshots/oneshot-shot-17.webp
coverAlt: "World Machine Edition window framing a red-lit room with a glowing white wall panel"
imageCredit: "Screenshot via Steam storefront (OneShot / OneShot: World Machine Edition, Future Cat Games / KOMODO)"
lastVerified: 2026-12-30
uniqueInfo: "The progress file is `Documents/My Games/Oneshot/save_progress.oneshot`, closing the window only saves on Steam, and the Countdown Room bed resets a NG+ loop that already sailed out of Barrens without deleting the file."
platform: "PC (Windows)"
---

There are two legitimate resets in OneShot, and they solve different problems. Deleting `save_progress.oneshot` starts a fresh loop from the beginning; sleeping in the bed in the Countdown Room rewinds a New Game Plus run that has already left Barrens by boat.

{{< figure src="/images/screenshots/oneshot-shot-06.webp" alt="Dark blue OneShot room with three small framed panels on the wall and a small figure below" caption="Three small framed wall panels above a dark blue floor; the starting room's computer is where the NG+ password hunt begins." >}}

## Reset method 1: the progress file

On Windows, the Steam remake stores progress in `Documents/My Games/Oneshot/save_progress.oneshot`. Remove that file while the game is closed, then launch OneShot again to begin a new playthrough. This is the standard way to create a clean NG+ loop after finishing the base game, and it is also what triggers the four `ONESHOT_password` image files in Documents for the `SOLSTICE` word.

Before deleting anything, note the official Steam storefront statement under "Closing the Game Window": **"Do not worry, it is safe to do so. It only saves your progress."** The Steam release therefore does not punish you for alt-tabbing or closing the window; you do not need a forced shutdown to manipulate saves. That safety note applies to the Steam remake (app 420530), not necessarily to the older 2014 original release.

## Reset method 2: the Countdown Room bed

{{< figure src="/images/screenshots/oneshot-shot-17.webp" alt="World Machine Edition window framing a red-lit room with a glowing white wall panel" caption="The red room with its glowing white wall panel appears inside the World Machine OS window." >}}

If you already started NG+, rode the boat out of Barrens and only then realised you skipped the Glowing Journal minecart, deleting the progress file is heavier than necessary. The Solstice wiki and Steam community walkthrough both document the intended correction: take Niko to the bed in the Countdown Room (often called the Clock Room) and sleep there. The run resets to an earlier point in the NG+ state so you can return to the mine entrance and take the clover trigger properly.

This bed reset is a route correction, not a general "new game" button. Once you have entered the mines and spoken with Prototype, the Solstice route is locked and the bed is no longer the tool for undoing that decision.

## Choosing between them

| Your situation | Use |
|---|---|
| Finished the base game and want a fresh NG+ | Delete `save_progress.oneshot` |
| In NG+, left Barrens by boat, missed the minecart | Sleep in the Countdown Room bed |
| Want to replay achievements from zero | Delete `save_progress.oneshot` |
| Already locked into Solstice and want to finish it | Do not reset; continue the route |

## What resetting does to codes

A fresh loop regenerates the six-digit safe code in `DOCUMENT.oneshot.txt`, so an old code copied from a previous run will fail. The `SOLSTICE` word, however, is fixed for all NG+ runs — [OneShot SOLSTICE Password: Where to Enter It in NG+](/guides/oneshot/solstice-password/) explains where to enter it. If you are recovering from a missed minecart instead, [OneShot Minecart Guide: Glowing Journal & Missed It Fix](/guides/oneshot/minecart-guide/) gives the exact clover condition.

## FAQ

**Does closing the game window erase my progress?**
No. The official Steam page says closing the window only saves progress.

**Where is the save file on Windows?**
`Documents/My Games/Oneshot/save_progress.oneshot` for the Steam release.

**Will the bed reset delete my achievements?**
No. Achievements are tracked by Steam separately from the progress file.

## Backing up before deleting

Because `save_progress.oneshot` is a single local file, deleting it is immediate and has no recycle step in the game itself. Copy the file to a backup folder before removing it if you want to keep a copy of a particular decision point. That is especially useful when testing the `SOLSTICE` door reuse or the Cedric battery branch, since you can restore the backup and compare both outcomes without replaying the entire opening hour.

## What the bed reset does and does not change

The Countdown Room bed is documented specifically for a New Game Plus run that left Barrens by boat before triggering the minecart. It rewinds the loop to a usable NG+ state so the mine entrance can be approached again. It is not a universal undo button for every decision: once Niko has entered the mines and spoken with Prototype, the Solstice route is locked, and you should continue forward or delete the progress file for a completely new loop.

## Steam save behaviour versus the 2014 original

The official Steam storefront's "Closing the Game Window" section states plainly that closing the window is safe and only saves progress. That reassurance belongs to the Steam remake (app 420530). Older discussions of OneShot sometimes refer to the original 2014 release, where improper window handling had harsher consequences. Check which build you own before following advice from an old forum thread, and rely on the current store page for your version.## After the reset

Once a fresh loop starts, inspect the opening computer and the four `ONESHOT_password` image files before making any other changes. That confirms that the NG+ flag and the external clue files were both generated cleanly. Then read a new `DOCUMENT.oneshot.txt` when you reach the cliff safe, because the six-digit number is tied to that specific save.

*Source note (verified 30 December 2026): save-on-window-close statement from the official Steam storefront (app 420530); file path, bed reset and route-lock behaviour from the OneShot wiki Solstice page and Steam community Solstice walkthrough, verified 30 December 2026. Back up the file before deleting if you want a second copy.*
