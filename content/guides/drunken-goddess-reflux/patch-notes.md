---
title: "Drunken Goddess Reflux Patch Notes: 1.0.2 and 1.0.1 Changes"
description: "Drunken Goddess Reflux patch notes for Ver.1.0.2 and Ver.1.0.1: the 0x11C7 Smart App Control fix, Strong Astaquila rate, View Hand and all quality-of-life changes."
date: 2026-12-26
draft: false
games: ["Drunken Goddess Reflux"]
categories: ["Guides"]
tags: ["Updates", "Troubleshooting", "PC"]
author: "85ES"
cover: /images/screenshots/dgr-shot-06.webp
coverAlt: "Drunken Goddess Reflux patch notes illustrated by the dim red stairway to a closed white door in Pandemonium"
imageCredit: "Screenshot via Steam storefront (Drunken Goddess Reflux, WHO YOU / Alliance Arts)"
lastVerified: 2026-12-26
platform: "PC (Windows)"
---

Only two post-launch patches have shipped for **Drunken Goddess Reflux**: **Ver.1.0.2 (17 December 2026)** and **Ver.1.0.1 (11 December 2026)**. Ver.1.0.2 fixes the Windows 11 Smart App Control startup failure behind the `0x11C7` error and adjusts Astaquila's appearance rate under Strong; Ver.1.0.1 fixes a drinking cutscene freeze and adds several long-requested accessibility and UI options.

This page lists every change published in the official notes and explains what each one actually changes for a player. For the full manual workaround if 0x11C7 persists, see our [not launching and crash fixes guide](/guides/drunken-goddess-reflux/not-launching/).

{{< figure src="/images/screenshots/dgr-shot-06.webp" alt="Dark red stairway leading to a closed white door in Drunken Goddess Reflux, used with the official patch notes" caption="Ver.1.0.2 addresses a launch block that happened before the game could even reach the bar." >}}

## Ver.1.0.2 — 17 December 2026

| Area | Official change | What it means |
|---|---|---|
| Windows 11 launch | "Fixed an issue on some Windows 11 systems where the game could fail to launch due to being blocked by 'Smart App Control'" | Removes the main cause of **0x11C7** / `CreateProcess() returned 11c7` for patched players. If you still hit it, the manual Smart App Control workaround is in our [not launching guide](/guides/drunken-goddess-reflux/not-launching/). |
| Balance | Adjusted the appearance rate of the **Astaquila** rule under **Strong** | Strong players see Astaquila more available early; the official note does not publish the new percentage, so exact rates remain community measurement. |
| Miscellaneous | Other minor fixes | No further itemized changes were published. |

The Astaquila change matters because of how the rule works: it **halves Femme's current Intoxication first**, then adds a bottle whose ABV equals her halved value. On Straight it requires the Goddess Fragment and Femme at ≥50% of her cap; on Strong, Ver.1.0.2 made it easier to encounter early, which gives Strong players another route to the Astaquila achievement — and one more dangerous heal to pay coins to remove. Our [all rules reference](/guides/drunken-goddess-reflux/all-rules/) and [Level 4 guide](/guides/drunken-goddess-reflux/level-4/) cover the rule's cost and interactions.

## Ver.1.0.1 — 11 December 2026

Ver.1.0.1 was the larger quality-of-life update, shipping three days after launch:

| Area | Official change | What it means |
|---|---|---|
| Crash / freeze | Fixed a soft-lock during the drinking cutscene | The animation that plays when a glass is chosen no longer leaves the game stuck. |
| Accessibility | Added **Special Effects ON/OFF** | Lets you disable visual effects if the drunk-vision or flash effects are uncomfortable. |
| Accessibility | Added **Exploration FOV** | Adjusts the field of view during 3D bar exploration. |
| Accessibility | Added **Movement Speed** | Lets you speed up walking around Pandemonium during exploration. |
| UI | Added **View Hand** button | You can inspect your cards before committing to a rule offer or glass, which is why our [cards guide](/guides/drunken-goddess-reflux/cards/) recommends checking your hand before every Change. |
| UI | Pause menu can now be opened while **Drunken Deception** is active | Previously the card animation blocked the menu; now you can pause mid-turn. |
| Progression | **Engagement Shot** achievement no longer requires winning a match first | Starting 99 Showdowns in Hell from the title screen unlocks it immediately. |

Two of these quietly change how you play. **View Hand** is the biggest tactical addition: knowing whether you hold Check, Demon's Blessing or Cool Off before accepting a rule like Brain Fog or Femme's Blessing is the difference between a profitable Double and a wasted reroll. **Movement Speed and Exploration FOV** matter because exploration has a lot of ground to cover — eight black rabbit locations, 19 notes, three paintings and the restroom mirror — and because some players experience the 3D bar as claustrophobic.

## What has *not* been patched

As of 26 December 2026 there is no Ver.1.0.3, no balance patch changing the 11 endings or 35 achievements, and no official fixed run time or new difficulty mode. The 258 Straight / 387 Strong Round 99 cap conflict between community guides is a **documentation discrepancy**, not a patch change — treat the in-game scoreboard as final (see our [99 Showdowns guide](/guides/drunken-goddess-reflux/99-showdowns/)).

Alliance Arts also published a separate revision history for its [Fan Content & Streaming Guidelines](/guides/drunken-goddess-reflux/streaming-guidelines/), with the latest partial revision on 16 December 2026; that is a policy document, not a game patch, and it does not change gameplay.

## How to check which version you have

Steam updates the game automatically when a patch is released. If you are hitting a bug that sounds fixed above, confirm Steam shows the game as up to date (right-click the game in your Library → **Properties → Installed Files → Verify integrity of game files** is a separate step that repairs missing files, not a version check). Note that verifying files does **not** fix the Smart App Control block, because that happens at the Windows level before the executable runs.

For the full symptom list and the one-way warning about turning Smart App Control off, read [Drunken Goddess Reflux Not Launching? 0x11C7 and Crash Fixes](/guides/drunken-goddess-reflux/not-launching/).

## FAQ

**What did Ver.1.0.2 fix?**
The Windows 11 Smart App Control launch block (0x11C7), plus an adjustment to Astaquila's appearance rate under Strong and minor fixes, released 17 December 2026.

**What did Ver.1.0.1 add?**
A fix for the drinking cutscene freeze, Special Effects ON/OFF, Exploration FOV, Movement Speed, the View Hand button, pausing during Drunken Deception, and the Engagement Shot achievement change — all on 11 December 2026.

**Does the patch change achievements or endings?**
No. The 35 achievements and 11 endings are unchanged; the only achievement-related change is that Engagement Shot no longer requires a prior match win.

**Will there be more updates?**
The official notes do not announce a roadmap. Alliance Arts' 10 December milestone post celebrated 3 million copies sold, but no dated future patch was listed as of 26 December 2026.

*Source note: official Ver.1.0.1 (11 December 2026) and Ver.1.0.2 (17 December 2026) patch notes from Steam News / GetNewsForApp for app 4150720, cross-checked against wikily.gg's patch-note archive and pukey.wiki's troubleshooting page, checked 26 December 2026.*
