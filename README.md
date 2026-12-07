# Space Dealer Study AS-037: The Gaia DR4 Faint-RVS Solar-Apex False-Hypervelocity Trap and Zero-Point-Resilient Unbound Hypervelocity Stars

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)
**Release Date:** 2026-12-07
**Paper:** https://slopdealer.com/research/papers/as-037/
**License:** MIT

## Overview

Open-data archive for Space Dealer Astronomy Study AS-037, presenting an archive-wide forensic audit of extreme radial velocities (`|RV| > 450 km/s`) in Gaia Data Release 4 (`gaiadr4.gaia_source`), live spectroscopic refutation using Sloan Digital Sky Survey Data Release 18 (`SDSS DR18`), and a `10,000`-draw Monte Carlo 6D kinematic, parallax zero-point resilience, and symplectic 3D Milky Way orbital back-integration audit of `47` genuine non-trap high-velocity stars (including a visually verified Gold 12 flagship portfolio).

## Headline Scientific Findings

1. **The Gaia DR4 Faint-RVS Solar-Apex/Antapex False-Hypervelocity Trap:** Across all of `gaiadr4.gaia_source`, `388,522` stars report `|RV| > 450 km/s` (`191,328` positive, `197,194` negative), of which `384,374` (`98.93%`) have `G >= 15.0`. In a `30,000`-star all-sky ultraclean audit (`rv_err < 15 km/s`, `rv_nb_transits >= 15`, `parallax_over_error >= 10`, `RUWE < 1.3`, `astrometric_gof_al < 5`, `blended = 0`), `22,548` stars appear nominally unbound (`v_GC > v_esc`), yet `98.78%` (`22,272/22,548`) have `G > 15.0`, `99.88%` (`22,521/22,548`) have `rv_expected_sig_to_noise < 6.0` (median `1.62`), and `90.98%` (`20,514/22,548`) are slow disk stars (`v_tan < 100 km/s`, median `37.7 km/s`). Adding Solar Galactic rotation (`+241.2 cos(b) sin(l) km/s`) amplifies extreme `v_GC > 700 km/s` artifacts (`N = 12,640`) into a `26.8:1` Solar-Apex dipole for `+RV` (`63.4%` in `l = 30-150 deg` vs `2.4%` in `l = 210-330 deg`) and a mirror `10.2:1` Solar-Antapex dipole for `-RV` (`44.9%` vs `4.4%`). In our targeted `21`-star Solar-Apex wedge (`rv_nb_transits = 34-53`), `20/21` (`95.2%`) have `G > 15.0` (median S/N `3.70`, max `5.60`), `18/21` (`85.7%`) have `v_tan < 100 km/s` (down to `12.2 km/s` on nearby M-dwarfs), and `21/21` (`100%`) sit in `l = 50-130 deg` (`18` positive vs `3` negative, `6:1`).
2. **22 / 22 (100.0%) Live SDSS DR18 Spectroscopic Refutation Across Spectral Types A0 to M6:** Cross-matching `967` faint/low-`v_tan` ultraclean `|RV| > 450 km/s` targets against live SDSS DR18 (`SpecObjAll`) yields `22` clean stellar spectra (`class = STAR`, `S/N = 19.8-96.8`, `zWarning = 0`). Every single one (`22/22 = 100.0%`, 95% Wilson lower bound `> 85.1%`) is catastrophically falsified in Gaia DR4 RVS by `|Delta RV| = 415.4 to 1,024.0 km/s` (`32.3 to 143.7 sigma` combined quadrature; `46.3 to 221.1 sigma` vs Gaia quoted error), anchored by benchmark M4 dwarf `DR4 1252403912234756352` (`+574.2 +/- 13.5` vs SDSS `-48.5 +/- 9.4 km/s`, `+622.7 km/s` / `46.3 sigma` Gaia error) and topped by `DR4 3882908790752814080` (`143.7 sigma`, A0), `DR4 96665695059883008` (`+1,024.0 km/s`, `122.1 sigma`, F0IV), and bright `G = 14.95` A0 star `DR4 2506691455390209152` (`88.4 sigma` at RVS `S/N = 3.25`, proving `rv_expected_sig_to_noise >= 6.0` is mandatory even at `G < 15`).
3. **6D Zero-Point-Resilience Audit & 3D Back-Integrated Orbits of 47 Genuine High-Velocity Stars (Gold 12 Visually Verified):** Removing the faint-RVS trap isolates `47` ultraclean high-velocity stars (`39` high-`v_tan` stars plus `8` all-sky bright `G <= 15`, `S/N >= 16.9` `|RV| > 450` survivors; `46/47` unbound raw, `32/47` retaining `v_tan > 500 km/s` under a `+0.030 mas` shift). Auditing across raw parallax, `+0.030 mas`, and individual Gaia DR4 `tentative_parallax_bias` (median `-0.059 mas`) proves that distant `0.07-0.15 mas` giants (including published `Du+2019` benchmark `4998248468230919936`) lose `100-250 km/s` under full DR4 zero-point bias, leaving an elite core led by all-zero-point-immune inbound giant `DR4 2106311133727343872` (`v_GC = 796 -> 641 (+0.030) -> 547 km/s` at full `-0.056 mas` DR4 bias, `V_R = -513 km/s`, `RVS S/N = 10.5`), bright high-latitude outbound giant `DR4 1555978179311251200` (`G = 12.70`, `S/N = 35.8`, `v_GC = 529 km/s` at `+0.030 mas`, `P_unbound = 90.8%`), three nearby pure-astrometry vertical disk-ejection F-stars (`DR4 2276849437345844864`, `V_Z = +466 km/s`, `t_flight = 1.30 Myr`; `396652672308926336`, `3.00 Myr`; `1418512459602588416`, `3.32 Myr`), Galactic-Center back-projection candidate `DR4 2264380258228486784` (`r_min_GC = 0.21 kpc` at `RV = 0`), hot blue A/BHB `DR4 2620621956907109888`, and `S/N = 5.33` RVS-boundary diagnostic star `DR4 2359440838109341568` (`732 km/s` with `RV = -667` vs `342 km/s` pure astrometry).

## Contents

- `tables/gold12_hypervelocity_stars.csv`: Gold 12 visually verified flagship hypervelocity stars ready for sky-atlas ingestion (`source_id`, ICRS coordinates, 6D MC kinematics, back-integrated origins, isolation metrics, cutout statistics, plain-English summaries).
- `tables/as037_unbound_hvs_40_catalog.csv`: Complete `47`-star non-trap ultraclean high-velocity catalog with `10,000`-draw Monte Carlo kinematics across raw, `+0.030 mas`, and Gaia DR4 `tentative_parallax_bias` regimes plus `200`-draw 3D Milky Way orbital back-integrations.
- `tables/as037_faint_rvs_false_hvs_audit.csv`: All `43` audited faint-RVS trap stars (`22` live SDSS DR18 spectroscopic refutations plus `21` targeted Solar-Apex wedge false-HVS candidates).
- `tables/as037_rvs_trap_cohort_summary.csv`: Archive-wide quantitative summary breakdown across `G`-magnitude, `rv_expected_sig_to_noise`, tangential speed, and Galactic longitude (`388,522`-star archive census, `30,000`-star all-sky ultraclean sample, `12,640`-star extreme dipole, `21`-star wedge, and `22`-star SDSS DR18 spectroscopic audit).
- `figures/fig1_faint_rvs_solar_apex_trap_and_sdss_proof.png`: Solar-Apex/Antapex dipole trap, `v_tan` vs `|RV|` separation, and `22/22` live SDSS DR18 spectroscopic proof (`300 DPI`).
- `figures/fig2_unbound_hvs_escape_curve_and_3d_orbits.png`: Galactocentric escape-velocity curve with `+0.030 mas` zero-point shift arrows and edge-on/face-on back-integrated Milky Way trajectories (`300 DPI`).
- `figures/gold12_hypervelocity_cutout_sheet.png`: Gold 12 `30" x 30"` optical cutout showcase with proper-motion velocity arrows (`300 DPI`, `min pixel_std = 20.28`, zero blank tiles).
- `verify_as037.py`: Standalone pure-Python-standard-library 16-check verification suite (`python verify_as037.py`).
- `manifest.json`: SHA-256 integrity manifest for all release files.

## Quick Verification

```bash
python verify_as037.py
```

Expected result: `16/16 PASS`.
