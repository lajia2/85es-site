---
title: "Can Gems Break in Abyssal Lapidary? Tool Tiers and Repairs"
description: "Yes, gems accumulate breakage in Abyssal Lapidary and lose value. Here is the two-tier tool rule, what Work Efficiency means, and which tools repair damage."
date: 2026-12-29
draft: false
games: ["Abyssal Lapidary"]
categories: ["Guides"]
tags: ["Tools", "How-to", "Beginner"]
author: "85ES"
cover: /images/screenshots/al-shot-05.webp
coverAlt: "Choose Tool screen in Abyssal Lapidary showing the Hand Drill with hardness 7, toughness 1 and 200 percent break efficiency"
imageCredit: "Screenshot via Steam storefront (Abyssal Lapidary, Light Worm / XD)"
lastVerified: 2026-12-29
platform: "PC (Windows)"
---

**Yes, gems can break in Abyssal Lapidary.** Breakage accumulates while you clear host rock and while you facet a stone, and the percentage shown on the appraisal card subtracts directly from its sale price. The reliable defence is the **two-tier tool rule**: pick a tool that works on the surrounding rock but reads **Invalid** on the gem, free visible gems early, and repair damage later with the Polishing Stone and Syringe.

{{< figure src="/images/screenshots/al-shot-05.webp" alt="Choose Tool screen in Abyssal Lapidary listing the Hand Drill, Fretsaw and Survey Torch, with the Hand Drill card showing 200 percent break efficiency, hardness 7, toughness 1, 4cm area, 200 durability and 150 handling speed" caption="Every tool carries its own hardness or toughness rating. The Hand Drill shown here is built for hard, lower-toughness rock — not for every stone in the ore." >}}

## Hardness, toughness and the two-tier rule

Every mineral has a **Hardness** rating (resistance to cutting and scraping) and a **Toughness** rating (resistance to impact). Tools specialise: the Point Chisel switches its **Hardness Rating**, the Gouge switches its **Toughness Rating**, and the rating you are not built for sits at a hidden floor of 1. That hidden floor is why a toughness tool can still chip a gem with hardness 1–2.

Press **F** for the Head Loupe, hover the host rock and note its ratings, then hover the gem and note its own ratings. Compare the tool's active rating against the gem:

| Tool rating vs mineral rating | Loupe readout | What happens |
|---|---|---|
| Equal or above | A work-efficiency percentage | Effective processing — damages the mineral |
| One level below | Low percentage | Inefficient, but damage is still possible |
| Two or more levels below | **Invalid** | The tool cannot process that mineral at all |

**Choose the tool for the rock around the gem, then check that it reads Invalid on the gem.** For example, community measurements on Sandstone (Hardness 2, Toughness 1) put the Point Chisel at Hardness Rating 2 at **49% work efficiency** on the rock, while an Ordinary Amethyst (Hardness 4) reads **Invalid** under the same tool. You can clear that rock freely without cutting the crystal.

The catch is the narrow-gap ore. **Apatite at H2/T2** has no two-tier safety gap available with starter tools whose minimum rating is 1, so there is no fully safe physical setting for it. If the gem and its rock sit close together, drop one level below the rock, accept slower work, and check whether the stone is worth the time before you start.

## Where breakage actually comes from

- **Tool strikes near the gem.** Even with the right tier, a blow near a crystal can add breakage; community testing saw one Marble piece climb from 5% to 34% while clearing rock around a Malachite.
- **Stress nodules connected to the gem.** A red flash on a nodule is not automatically gem damage — check the actual Breakage percentage with the loupe. A nodule fused to the crystal, however, damages it when it bursts; nodules in plain rock are usually safe.
- **Fault lines baked into the ore.** Some stones spawn with fractures already present, or with a fault line running through the crystal. If a gem starts at 25% breakage and ends extraction at 25%, your method added no damage at all.
- **The Crusher.** The Crusher (Emerald Licence, 450 coins) frees every gem in a load but leaves them heavily damaged — community measurements on whole ores run **56–94% breakage**, and it damages loose gems too. Patch 1.0.6 fixed job restarts, the collect-fragments button and full-Storage ore loss, and added 60 kg of Crusher capacity, but the patch notes do not change the breakage damage. Do not crush any ore holding a gem you want to facet.
- **Faceting.** The faceting table previews Breakage Rate, Cut, Cutting Skill and Final Value before you commit. Some cuts carry a negative breakage modifier — the official store screenshot of a Perfect Ruby Table Cut shows **-6%** breakage alongside its final value.

{{< figure src="/images/screenshots/al-shot-06.webp" alt="Perfect Ruby Table Cut result screen in Abyssal Lapidary showing breakage rate, impurity rate and final value" caption="The faceting table grades every cut before you commit: breakage rate, impurity rate and final value sit on the same result screen." >}}

## How to repair a damaged gem

Repair exists, but it unlocks late and it does not restore mineral weight that has already been destroyed:

| Tool | Unlock | Price (community) | What it fixes |
|---|---|---|---|
| **Polishing Stone** | Emerald Licence, from Mason | **2,600 coins** | Surface breakage at the Ore Workbench; cannot reach deep internal fractures |
| **Syringe + Repair Grease** | Sapphire Licence, from Mason | **10,400 coins** | Internal break points; Ordinary Repair Grease has a listed **8% minimum damage rating** per break point |
| **Tool Repair station** | Available from the start | — | Restores tool durability, not gem breakage |

The 8% floor is **per break point, not for the whole gemstone**, so a stone at 5% breakage can still come down to 2–3% after a syringe treatment. Polishing Stone upgrades cost **500 coins** (durability 12 → 24) and **650 coins** (efficiency 100% → 150%); check whether the damage is surface-accessible before paying for either. If several passes stop lowering the displayed Breakage percentage, the remaining fracture is internal.

A damaged stone that cannot be saved has one last outlet: community testing found the Collector's raw-order breakage penalty was **-70% at 66%, 68% and 93% breakage alike**, so a crushed high-grade gem can sometimes bring more as a raw Collector delivery than as a cut stone. Orders with a **Max. Breakage** condition will reject it.

## A five-step extraction routine

1. **Inspect at the counter before buying.** Hold F over the ore with the Head Loupe and record the gem's starting Breakage percentage and both rating pairs; skip stones with a visible crack through the crystal.
2. **Pick the tool for the host rock and verify Invalid on the gem.** Use Q / E to switch the active rating and re-check both readouts.
3. **Free visible gems early.** Clear the rock around an exposed crystal and lift it out before a shockwave or nodule chain reaction reaches it.
4. **Check nodules before popping them.** If a nodule touches the crystal, work around it or use acid only on acid-resistant gems (check the Codex first). For fine work near a stone, the Hand Drill (400 coins, 4 cm area) and Fretsaw (200 coins) limit the impact area.
5. **Repair or downgrade.** If breakage is already high, repair it; if it cannot be saved, saw off the cracked part, sell it raw to the Collector when no breakage limit applies, or route it to a low-value commission.

{{< figure src="/images/screenshots/al-shot-03.webp" alt="Inspecting raw ore with a loupe at the Vermilion House counter, with a Superb Diamond tooltip showing gem grade, hardness and value" caption="Read the appraisal card before you strike: hardness, toughness and starting breakage decide which tool is safe." >}}

## Where to go next

- [Abyssal Lapidary Precious Metals: How to Get Gold and Silver](/guides/abyssal-lapidary/precious-metals/) — working metal-bearing ore without destroying the gems beside it.
- [Abyssal Lapidary Beginner Guide: First Shifts, Easy Money](/guides/abyssal-lapidary/beginner-guide/) — the first-day route and commission priorities.
- [Abyssal Lapidary Gem Effects: Best Buffs and Debuffs Ranked](/guides/abyssal-lapidary/gem-effects/) — why a clean stone matters for jewellery builds.
- [Abyssal Lapidary Guides](/games/abyssal-lapidary/) — every page in this series.

## FAQ

**Can gems break in Abyssal Lapidary?**
Yes. Gems gather breakage during extraction and faceting, and the percentage directly lowers the sale price. Some ores also spawn with fractures already present.

**How do you avoid breaking gems?**
Set your tool at least two tiers below the surrounding rock so the gem reads **Invalid** under the Head Loupe, free visible gems early, and avoid stress nodules fused to the crystal.

**Can you fix a broken gem?**
Partly. The Polishing Stone (Emerald Licence) reduces surface breakage, and the Syringe with Repair Grease (Sapphire Licence) treats internal break points down to an 8% floor per break point. Neither restores lost weight.

**Does the Crusher break gems?**
Yes — community measurements on whole ores range from **56% to 94% breakage**, and already-free gems get damaged too. Use the Crusher for metal ore and rock, and open gem-bearing ore by hand.

*Source note: official tool descriptions and the Perfect Ruby Table Cut screen from the Steam storefront (app 3797790); Crusher and Storage fixes from Patch 1.0.6 notes; two-tier rule, Work Efficiency thresholds, repair tool prices, Collector penalty and Crusher breakage ranges from player-measured guides on abyssallapidary.org, allthings.how, cixgaming.com and gamerblurb.com, cross-checked 29 December 2026 for version 1.0.7. The developer has not published a breakage formula, so no percentage table is asserted as official.*
