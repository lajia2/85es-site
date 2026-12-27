---
title: "Probably Stolen Dream Dust: Recipe, Temperatures and Purity"
description: "Probably Stolen Dream Dust guide: the Dream Cap recipe, 40-50C extraction window, filtering, overnight evaporation, Chem Finisher output and Pure 99% grade."
date: 2026-12-27
draft: false
games: ["Probably Stolen"]
categories: ["Guides"]
tags: ["Chemistry", "How-to", "PC"]
author: "85ES"
cover: /images/screenshots/ps-shot-09.webp
coverAlt: "Probably Stolen Dream Dust recipe guide showing the Chem Finisher with Vial of Dream Dust and the Chemist Storage Bay"
imageCredit: "Screenshot via Steam storefront (Probably Stolen, Questing Goose Studio / tinyBuild)"
lastVerified: 2026-12-27
platform: "PC (Windows)"
---

**Probably Stolen Dream Dust** is made by blending Dream Caps into a mush, extracting with alcohol at **40–50°C**, filtering out solids, evaporating all remaining liquid overnight and bottling the dry extract in a **Chem Finisher** at **2 mL per vial**. Reaching **Pure grade (≥99% purity)** requires controlling both the impurities in your feed and the contamination the finisher introduces.

Our [chemistry guide](/guides/probably-stolen/chemistry-guide/) deliberately stops at the developer-confirmed purity system and machine names because no official recipe table is published. This page fills in the step-by-step community-tested recipe, with every measured number labeled as community data rather than an official specification.

{{< figure src="/images/screenshots/ps-shot-09.webp" alt="Chem Finisher screen in Probably Stolen showing Vial of Dream Dust with Not Enough Reagent, beside the Chemist Storage Bay and hydroponics" caption="The Chem Finisher only accepts fully dried extract; the 'Not Enough Reagent' or liquid-detected status usually means another night in the Evaporator." >}}

## Equipment and inputs

| Item | Role |
|---|---|
| **Dream Caps** | Raw mushroom input (Dream Cap Mushroom; Nightmare Caps are a separate, higher-tier product) |
| **Blender** | Turns Dream Caps into Dream Cap Mush; chemical modules reduce material loss |
| **Heating Plate** | Converts mush + alcohol into Dream Cap Extract at controlled temperature |
| **Composition Spectrometer** | Reads actual component volumes — the key tool for purity |
| **Alcohol** | Solvent; Nudka (45% alcohol), Wine (20%) or Mini Alcohol Bottles from Chemical Supplies crates. **Rubbing Alcohol is not usable** for this recipe |
| **Kotton Fabric + Water Filter** | Two separate filtration stages: fabric catches plant matter and physical debris; the water filter catches minerals, organic waste and physical pollutants |
| **Acidic Solution** | Converts Protein into insoluble shreds |
| **Evaporator + Energy Cell** | Removes water, alcohol and lipid binder overnight (6 kJ per cycle for the base machine, up to 300 mL per night) |
| **Chem Finisher** | Bottles the dried extract into a Vial of "Dream Dust" (2 mL per vial, base value 18 credits) |

**Unlocking the lab:** the Chemist start comes with the machines; other starts can buy the **Retired Chemist** referral through Wild's Network for **1,000 Favors**, which provides a starter kit and a weekly visitor selling chemistry supplies and equipment.

## Step-by-step recipe

1. **Blend the Dream Caps.** Put caps in the Blender `INPUT` with a liquid container attached and press Start. Scan the output and record the **Dream Cap Mush** volume only — water and other components in the container do not count toward the solvent ratio. Blender chemical modules reduce loss: **0 / 1 / 2 / 3 / 4 modules = 35% / 20% / 10% / 5% / 0% loss**.
2. **Add 5× actual alcohol.** Community-tested guides put the optimal ratio at **at least 5× the measured mush volume** (some older guides say 3–6×). For 20 mL of mush, prepare 100 mL of *actual alcohol*; using 70% alcohol solution, that is roughly 143 mL of liquid. Alcohol is not consumed by the extraction reaction, so one measured portion can serve a whole batch — but extra water increases Evaporator workload.
3. **Heat at 40–50°C, aiming for 40–44°C.** Extraction starts at **40°C**. Dream Cap Mush degrades into plant matter **above 50°C** (with measurable loss starting at 55°C), and Dream Cap Extract itself degrades **above 60°C**; alcohol boils at 78°C. An unupgraded Heating Plate's target is locked at 99°C, so use `LOW` / `OFF` toggling and watch the **actual container temperature** with the spectrometer. Stop when the mush reading hits 0 and the extract reading stops rising. Under 5× alcohol, at most about **half** the processed mush becomes extract; the rest becomes plant matter.
4. **Treat protein, then filter twice.** Scan for Protein and add Acidic Solution in small doses until it turns into insoluble shreds, then neutralize leftover acid. Filter **after extraction** (filtering early discards unreacted mush): first through **Kotton Fabric** for plant matter and shreds, then through a **Water Filter** for minerals, organic waste and physical pollutants. Microbes die in mixtures with ≥40% alcohol, or can be handled with a UV lamp.
5. **Evaporate overnight.** Put the filtered container in the Evaporator's **main container slot** with a charged Energy Cell and end the day. Base machine removes up to **300 mL** of water, alcohol and lipid binder per successful night (6 kJ). The drying check for the Chem Finisher requires those evaporative liquids to total **≤0.1 mL** — large or heavily diluted batches may need several nights. The distillate slot collects recovered solvent; an empty distillate slot does not block drying.
6. **Bottle in the Chem Finisher.** Select the "Vial of 'Dream Dust'" recipe and press Output. Each vial consumes **2 mL** of dried extract (20 mL of good dry extract = 10 vials), with a base value of **18 credits**. The finisher can replace a fraction of the feed with physical contamination: **12% bare, 1% with three modules, 0% with four modules**. Scan the finished vial, not just the input container, to see the actual grade.

## Hitting Pure grade (≥99%)

**Pure** requires at least **99% purity** in the finished vial and pays a **+135% price premium** over base value. Two mistakes ruin it:

- **Residual liquid.** Water, alcohol and lipid binder over 0.1 mL trigger "Liquid raw material detected" and block output entirely. Give it another Evaporator night.
- **Finisher contamination.** Even clean feed can be downgraded by a bare Chem Finisher's 12% replacement. Install Chemical Equipment Modules — or four modules for zero added contamination — before bottling a premium batch.

Every residual impurity in the feed (plant matter, protein shreds, minerals, organic waste, physical pollutants, microbes) drags down the extract's share of the vial. Use the spectrometer at each stage rather than guessing from volume; total container volume is not the same as Dream Cap Extract volume.

## Dream Dust vs Nightmare Dust

| Product | Input | Dry extract per vial | Base value | Contraband tier |
|---|---|---:|---:|---|
| **Dream Dust** | Dream Cap Mushroom | 2 mL | 18 credits | 2 (drug) |
| **Nightmare Dust** | Nightmare Cap Mushroom | 4 mL | 36 credits | 3 (poison) |

Keep the two mushroom mashes in separate containers. Changing the Chem Finisher recipe to Nightmare Dust does **not** convert ordinary Dream Cap Extract into Nightmare Dust; the recipe only determines how the existing dry components are bottled.

## FAQ

**What temperature should Dream Caps be heated to in Probably Stolen?**
Keep the actual container between **40 and 50°C**, with **40–44°C** the safe window. Mush begins degrading above 50°C and extract above 60°C.

**How much alcohol does Dream Dust need?**
Community-tested guides use **at least 5× the measured Dream Cap Mush volume** in actual alcohol (some list 3–6×). Measure the mush with the Composition Spectrometer first, and account for the alcohol percentage of the bottle you pour.

**Why does my Chem Finisher say liquid detected?**
Water, alcohol and lipid binder still total more than **0.1 mL**. Put the container in the powered Evaporator for another night and rescan.

**What purity is Pure grade?**
**99% or higher** in the finished vial, which pays a +135% premium over the 18-credit base value.

*Source note: step-by-step numbers from probablystolenguide.com's Chemistry 101 and Dream Dust production guides, probablystolen.gamertw.com's chemist guide and games.gg's Pure Dream Dust guide (checked 27 December 2026). No official recipe table is published; all ratios, temperatures, module percentages and prices above are community-measured and should be checked against in-game tooltips in your build.*
