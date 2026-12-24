---
title: "Drunken Goddess Reflux Not Launching? 0x11C7 and Crash Fixes"
description: "Drunken Goddess Reflux not launching? How to fix the 0x11C7 Smart App Control block on Windows 11, what Ver.1.0.2 changed, and Steam Deck freeze fixes."
date: 2026-12-24
draft: false
games: ["Drunken Goddess Reflux"]
categories: ["Guides"]
tags: ["Troubleshooting", "PC"]
author: "85ES"
cover: /images/screenshots/dgr-shot-06.webp
coverAlt: "A dark red stairway in Drunken Goddess Reflux leading down to a closed white door, with framed paintings and wall candles along the corridor"
imageCredit: "Screenshot via Steam storefront (Drunken Goddess Reflux, WHO YOU / Alliance Arts)"
lastVerified: 2026-12-24
platform: "PC (Windows)"
---

If Drunken Goddess Reflux refuses to start — the Play button flips back to green and the game never opens — the most common cause since launch is not your graphics card or a corrupt download. It is **Windows 11's Smart App Control** blocking the game's executable and the launch failing with **0x11C7** (`CreateProcess() returned 11c7`). Developer WHO YOU fixed that specific case in **Ver.1.0.2** on 17 December 2026.

This page covers the official fix, the manual workaround if the patch did not help, and the other startup and freeze problems that have been reported, including the Steam Deck case.

{{< figure src="/images/screenshots/dgr-shot-06.webp" alt="A dim red staircase in Drunken Goddess Reflux with a white door at the bottom, paintings on the left wall and candles on the right" caption="Most launch failures on Windows 11 come from the operating system blocking the executable, not from the game files." >}}

## What the 0x11C7 error looks like

Players who hit this problem report the same three symptoms:

- The game never opens on Windows 11. Steam briefly shows it running, then nothing, or a launch error mentions **0x11C7** and `CreateProcess() returned 11c7`.
- Windows Event Viewer logs a **Code Integrity** event with ID **3033**, naming the game's executable, `PUKEY_GODDESS_SHOT_TRICK.exe`.
- **Verifying the game files in Steam does not help**, because nothing is missing or damaged. The block happens before the game runs.

In plain terms: Smart App Control is a Windows 11 security feature that only lets signed, trusted applications run. The game's executable is not on its trust list, and Smart App Control has no option to add it.

## The official fix: update to Ver.1.0.2

WHO YOU's patch notes for **Ver.1.0.2 (17 December 2026)** list this as the first fix:

> Fixed an issue on some Windows 11 systems where the game could fail to launch due to being blocked by "Smart App Control"

So the first step is simply to make sure you have the patch:

1. Open Steam and let Drunken Goddess Reflux finish updating (or right-click the game and check its properties for the installed version).
2. Launch the game from Steam and try again.
3. If it still fails with 0x11C7, move to the manual fix below.

## If it still will not start: turn Smart App Control off

This is the fix the community has been using since launch, and it is a Windows setting rather than a game setting. You need administrator rights on the PC.

1. Press **Win + R**, type `windowsdefender://smartapp/` and press Enter. This opens the Smart App Control settings page directly. You can also get there from **Windows Security → App & browser control → Smart App Control settings**.
2. Set Smart App Control to **Off**.
3. Start Drunken Goddess Reflux from Steam again. The 0x11C7 error should be gone.

**Read this warning first.** Microsoft's own notice on that settings page says Smart App Control can only be turned back on by **resetting Windows**. It is a one-way switch. Turning it off also removes that protection for every other app on the PC, so make the decision deliberately before you flip it. There is no way to whitelist a single game in Smart App Control, so "allow just this one" is not an option Microsoft offers.

## Other startup problems

### The game freezes at the first drink

**Ver.1.0.1 (11 December 2026)** addressed a freeze during the drinking cutscene. If your game stops responding at the first sip on PC, update to the current build (1.0.2 includes the 1.0.1 fixes) before anything else.

### Steam Deck and Linux: stuck on the first glass

Steam Deck shows the game as **Verified**, and it should run out of the box. If it hangs on the first drink or refuses to get past the opening on Deck or another Linux system, the community workaround is a Proton switch:

1. In Steam, right-click Drunken Goddess Reflux → **Properties → Compatibility**.
2. Tick **Force the use of a specific Steam Play compatibility tool**.
3. Pick **Proton Experimental** (or Proton-CachyOS) from the drop-down.
4. Restart the game.

### The game starts but crashes during a match

If the game launches and then closes mid-run, the cause is usually outside the Smart App Control issue. Check the basics in this order:

- **Update the game** to Ver.1.0.2. The same patch also adjusted the appearance rate of the Astaquila rule under the Strong setting and lists "various other minor fixes".
- **Update your graphics driver** — the game asks for a GeForce GTX 1050 Ti (4 GB) or equivalent, and old drivers are the usual reason for crashes on budget laptops.
- **Verify the files** in Steam only at this point. It will not fix 0x11C7, but it does fix a genuinely interrupted download.
- **Report it** in the Steam Discussions hub for app 4150720, or attach your log and save to the report so the developer can reproduce it.

## Minimum specs and install size

The Steam store page lists the following minimum requirements. The Recommended column repeats the Windows version and does not raise the CPU or GPU.

| | Minimum |
|---|---|
| OS | Windows 10 / 11 (64-bit) |
| Processor | Intel Core i5-9400 |
| Memory | 8 GB RAM |
| Graphics | GeForce GTX 1050 Ti (4 GB) |
| Storage | 2 GB available space |

The installed game is much smaller than that: community reports put the download at roughly **1.09 GB**. The game is single-player only, supports controllers, and uses Steam Cloud, so your progress follows your Steam account between PCs.

## Where your save file lives

If you need to back up progress before reinstalling or moving to another PC, the save folder is:

`%USERPROFILE%\AppData\LocalLow\AllianceArts\PUKEY_GODDESS_SHOT_TRICK\`

The files inside are the game's `.sav` files. Steam Cloud mirrors this folder, with a sync limit of 120 files or 10,000,000 bytes, so a local backup before troubleshooting costs nothing and protects your endings and achievements progress.

## FAQ

**What is error 0x11C7 in Drunken Goddess Reflux?**
It is a Windows 11 Smart App Control block. The launch fails because the game's executable is not a trusted, signed application, and the system reports it as `CreateProcess() returned 11c7`.

**Does verifying game files in Steam fix 0x11C7?**
No. Nothing is corrupt, so Steam has nothing to repair. The fix is either installing Ver.1.0.2, which addresses Smart App Control directly, or turning Smart App Control off.

**Is it safe to turn Smart App Control off?**
Turning it off lowers protection for every app on that PC, and Microsoft warns it cannot be switched back on without resetting Windows. Only do it if you accept both points; if you are unsure, wait for the patch and report the problem in the Steam forums.

**Does Ver.1.0.2 fix the launch problem on its own?**
It fixes the case where the game "could fail to launch due to being blocked by Smart App Control". If you still get 0x11C7 after updating, the manual fix above is the remaining step.

**The game freezes on Steam Deck when I take the first drink. What works?**
Force a Proton compatibility tool (Proton Experimental or Proton-CachyOS) in the game's Compatibility settings and restart. Ver.1.0.1 fixed a drinking-cutscene freeze on PC, so make sure the Deck build is up to date too.

*Source note: Ver.1.0.2 and Ver.1.0.1 patch notes from Steam News for app 4150720 (17 and 11 December 2026); minimum requirements, Steam Cloud limits and Steam Deck Verified status from the Steam store page for app 4150720; the 0x11C7 symptoms, Event Viewer 3033 detail and Smart App Control steps from community documentation (pukey.wiki troubleshooting pages, December 2026) and Microsoft's Smart App Control description. Checked 2026-12-24.*
