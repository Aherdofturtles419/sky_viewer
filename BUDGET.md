# Budget: All-sky survey

Rough cost estimate for the all-sky survey that will become the sky viewer's background layer.

> These are **ballpark US prices (estimated 2026-11-27) from general knowledge, not current quotes**. Check real prices before buying. Used gear is often much cheaper.
>
> The GoTo Dobsonian budget lives in the `observatory-hub` repo (`BUDGET.md`).

## Already owned (no cost)
- Nikon Z5
- ZWO AM3 mount (takes Vixen dovetails)
- Capture PC with NINA
- PixInsight

## Core purchases

| Item | Low (used/budget) | High (new) | Notes |
|---|---|---|---|
| Samyang 135mm f/2 ED UMC (Nikon F) | $250 | $550 | Used copies are common |
| FTZ / FTZ II adapter | $120 | $300 | A used original FTZ works fine |
| Astrodymium RS-135 rings | $80 | $150 | Price is a guess; check the retailer |
| Vixen dovetail bar (Astrodymium RS-DBAR) | $30 | $60 | |
| Dew heater strap (77 mm lens) + controller | $25 | $80 | Essential on dewy Ohio nights |
| Z5 dummy battery / external power | $25 | $70 | For multi-hour runs |
| Flat panel (small LED tracing pad) | $20 | $50 | Needed for seamless flats |
| External SSD (1–2 TB) | $70 | $150 | 350 panels of raw frames add up fast |
| **Core total** | **≈ $620** | **≈ $1,400** | |

**Realistic middle:** about **$600–1,000**.

## Cheaper route
Buy a used **Canon EF** version of the lens and a $30–60 third-party EF-to-Z adapter instead of the FTZ. That saves about $100–250, and the core total drops to roughly **$450–600**. You lose the aperture data in EXIF, but the lens still has a manual aperture ring.

## Optional upgrades

| Item | Low | High | Notes |
|---|---|---|---|
| ZWO EAF autofocuser (with the Astrodymium EAF ring version) | $200 | $250 | The EAF ring version was out of stock as of 2026-11-27 |
| Astro-modify the Z5 (H-alpha) | $300 | $500 | Big gain on nebulae, but permanent |

## Free software
ASTAP (plate solving), astropy / `reproject`, Montage (background matching), and Aladin Hipsgen (tiling).

## Not included
- Observatory structure (pier, roof, power)
- Processing computer upgrades, if the home PC turns out to be too slow for the full mosaic
