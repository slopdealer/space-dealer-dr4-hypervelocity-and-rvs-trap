# Spurious Faint-Star Gaia DR4 Radial Velocities Above 450 km/s, and 47 High-Velocity Stars of Which At Most Two Stay Unbound (AS-037)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)
**Release Date:** 2026-12-07
**Paper:** https://slopdealer.com/research/papers/as-037/
**License:** MIT

> **Correction notice (9 December 2026).** 3 objects are relabelled after a SIMBAD re-check; 1 cross-reference to earlier studies is added. See the [notice at the end of this file](#correction-notice-9-december-2026) and `tables/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Note (9 December 2026).** Some objects in this study have existing catalogue entries that the text does not mention. See [Further catalogue entries](#further-catalogue-entries-9-december-2026) below.

> **Standard checks notice (9 December 2026).** 1 object is relabelled after standard astronomical checks; a note is added for 1 object. See the [notice in this file](#standard-checks-notice-9-december-2026) and `tables/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Catalogue audit notice (11 December 2026).** 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `tables/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Overview

Open-data archive for Space Dealer Astronomy Study AS-037, presenting an archive-wide forensic audit of extreme radial velocities (`|RV| > 450 km/s`) in Gaia Data Release 4 (`gaiadr4.gaia_source`), live spectroscopic refutation using Sloan Digital Sky Survey Data Release 18 (`SDSS DR18`), and a `10,000`-draw Monte Carlo 6D kinematic, parallax zero-point resilience, and symplectic 3D Milky Way orbital back-integration audit of `47` genuine non-trap high-velocity stars (including a visually verified Gold 12 flagship portfolio).

## Headline Scientific Findings

1. **The Gaia DR4 Faint-RVS Solar-Apex/Antapex False-Hypervelocity Trap:** Across all of `gaiadr4.gaia_source`, `388,522` stars report `|RV| > 450 km/s` (`191,328` positive, `197,194` negative), of which `384,374` (`98.93%`) have `G >= 15.0`. In a `30,000`-star all-sky ultraclean audit (`rv_err < 15 km/s`, `rv_nb_transits >= 15`, `parallax_over_error >= 10`, `RUWE < 1.3`, `astrometric_gof_al < 5`, `blended = 0`), `22,548` stars appear nominally unbound (`v_GC > v_esc`), yet `98.78%` (`22,272/22,548`) have `G > 15.0`, `99.88%` (`22,521/22,548`) have `rv_expected_sig_to_noise < 6.0` (median `1.62`), and `90.98%` (`20,514/22,548`) are slow disk stars (`v_tan < 100 km/s`, median `37.7 km/s`). Adding Solar Galactic rotation (`+241.2 cos(b) sin(l) km/s`) amplifies extreme `v_GC > 700 km/s` artifacts (`N = 12,640`) into a `26.8:1` Solar-Apex dipole for `+RV` (`63.4%` in `l = 30-150 deg` vs `2.4%` in `l = 210-330 deg`) and a mirror `10.2:1` Solar-Antapex dipole for `-RV` (`44.9%` vs `4.4%`). In our targeted `21`-star Solar-Apex wedge (`rv_nb_transits = 34-53`), `20/21` (`95.2%`) have `G > 15.0` (median S/N `3.70`, max `5.60`), `18/21` (`85.7%`) have `v_tan < 100 km/s` (down to `12.2 km/s` on nearby M-dwarfs), and `21/21` (`100%`) sit in `l = 50-130 deg` (`18` positive vs `3` negative, `6:1`).
2. **22 / 22 (100.0%) Live SDSS DR18 Spectroscopic Refutation Across Spectral Types A0 to M6:** Cross-matching `967` faint/low-`v_tan` ultraclean `|RV| > 450 km/s` targets against live SDSS DR18 (`SpecObjAll`) yields `22` clean stellar spectra (`class = STAR`, `S/N = 19.8-96.8`, `zWarning = 0`). Every single one (`22/22 = 100.0%`, 95% Wilson lower bound `> 85.1%`) is catastrophically falsified in Gaia DR4 RVS by `|Delta RV| = 415.4 to 1,024.0 km/s` (`32.3 to 143.7 sigma` combined quadrature; `46.3 to 221.1 sigma` vs Gaia quoted error), anchored by benchmark M4 dwarf `DR4 1252403912234756352` (`+574.2 +/- 13.5` vs SDSS `-48.5 +/- 9.4 km/s`, `+622.7 km/s` / `46.3 sigma` Gaia error) and topped by `DR4 3882908790752814080` (`143.7 sigma`, A0), `DR4 96665695059883008` (`+1,024.0 km/s`, `122.1 sigma`, F0IV), and bright `G = 14.95` A0 star `DR4 2506691455390209152` (`88.4 sigma` at RVS `S/N = 3.25`, proving `rv_expected_sig_to_noise >= 6.0` is mandatory even at `G < 15`).
3. **6D Zero-Point-Resilience Audit & 3D Back-Integrated Orbits of 47 Genuine High-Velocity Stars (Gold 12 Visually Verified):** Removing the faint-RVS trap isolates `47` ultraclean high-velocity stars (`39` high-`v_tan` stars plus `8` all-sky bright `G <= 15`, `S/N >= 16.9` `|RV| > 450` survivors; `46/47` unbound raw, `32/47` retaining `v_tan > 500 km/s` under a `+0.030 mas` shift). Auditing across raw parallax, `+0.030 mas`, and individual Gaia DR4 `tentative_parallax_bias` (median `-0.059 mas`) proves that distant `0.07-0.15 mas` giants (including published `Du+2019` benchmark `4998248468230919936`) lose `100-250 km/s` under full DR4 zero-point bias, leaving at most one or two stars unbound under the DR4 bias, including the inbound giant (unbound only in the Deason et al. 2019 model) `DR4 2106311133727343872` (`v_GC = 796 -> 641 (+0.030) -> 547 km/s` at full `-0.056 mas` DR4 bias, `V_R = -513 km/s`, `RVS S/N = 10.5`), bright high-latitude outbound giant `DR4 1555978179311251200` (`G = 12.70`, `S/N = 35.8`, `v_GC = 529 km/s` at `+0.030 mas`, `P_unbound = 90.8%`), three nearby pure-astrometry vertical disk-ejection F-stars (`DR4 2276849437345844864`, `V_Z = +466 km/s`, `t_flight = 1.30 Myr`; `396652672308926336`, `3.00 Myr`; `1418512459602588416`, `3.32 Myr`), Galactic-Center back-projection candidate `DR4 2264380258228486784` (`r_min_GC = 0.21 kpc` at `RV = 0`), hot blue A/BHB `DR4 2620621956907109888`, and `S/N = 5.33` RVS-boundary diagnostic star `DR4 2359440838109341568` (`732 km/s` with `RV = -667` vs `342 km/s` pure astrometry).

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

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 3 objects with a specific SIMBAD type or at least five references: **3** are already known in the literature as the same kind of object and are now listed as independent recoveries, not discoveries. 1 object presented in this study was also reported in an earlier study of this programme. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `1555978179311251200` | Gaia DR4 1555978179311251200 | 2MASS J12554876+5050510 | chemically peculiar star | 5 | **Known Object (Independent Recovery).** Already in the literature as SIMBAD-typed hypervelocity star candidate (Gaia DR2 unbound study) (SIMBAD: 2MASS J12554876+5050510, 5 references). This row is an independent recovery, not a new discovery. |
| `4998248468230919936` | Gaia DR4 4998248468230919936 | Gaia DR3 4998248468230919936 | high-velocity star | 2 | **Known Object (Independent Recovery).** Already in the literature as hypervelocity star candidate from Du et al. 2019 (SIMBAD: Gaia DR3 4998248468230919936, 2 references). This row is an independent recovery, not a new discovery. |
| `6121956124983072768` | Gaia DR4 6121956124983072768 | Gaia DR3 6121956124983072768 | high-velocity star | 1 | **Known Object (Independent Recovery).** Already in the literature as high-velocity star candidate from Gaia DR2 unbound-star study (SIMBAD: Gaia DR3 6121956124983072768, 1 reference). This row is an independent recovery, not a new discovery. |

Object also reported in an earlier study of this programme:

- `2106311133727343872`: first reported in AS-018 (https://slopdealer.com/research/papers/as-018/).

## Further catalogue entries (9 December 2026)

The SIMBAD re-check recorded elsewhere in this file searched within 3 arcseconds of the Gaia 2016 position. That radius misses stars with large proper motions, and that re-check did not include the variable-star catalogues. A further check run on the same day found the additional entries below. The check searched SIMBAD at the year-2000 position of each star and matched positions against AAVSO VSX, the ASAS-SN variable star catalogue, the ZTF catalogue of periodic variables (Chen et al. 2020) and the Multiple Star Catalog (Tokovinin 2018).

Where the text above describes one of these objects as uncatalogued, new, absent from VSX or unclassified, this table supersedes that description. The measurements reported in this study are not changed by this section.

| Gaia DR4 source ID | Name used in this study | Existing entry | Catalogue | Listed type | Separation (arcsec) |
|---|---|---|---|---|---|
| `2106311133727343872` | Gaia DR4 2106311133727343872 | ASASSN-V J190315.94+445330.3 | ASAS-SN variable stars | ROT; period 1.0421 d | 0.34 |

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 2 objects of this study are affected: **1** is now listed as under review because a decisive check failed; for **1** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `2359440838109341568` | Gaia DR4 2359440838109341568 | **Under Review (Failed Standard Check)** (was Gold Discovery) | Catalogued as GD 684 in the Giclas proper-motion lists (1972, 1980); its high-velocity reading rests on an RVS spectrum with S/N 5.33, below the S/N 6 cut. The Gaia radial velocity of -667.1 km/s is given an outlier probability of 0.76 by Gaia's classifier (above 0.5), so it should not be used as the star's velocity. |
| `6891260874515781632` | Gaia DR4 6891260874515781632 | Unchanged: Under Review (Failed Standard Check) | Gaia epoch velocities scatter by 110 km/s against 16 km/s errors, so the combined velocity is not a systemic value; the escape test gives a 7 to 10% chance of being unbound. Gaia's epoch velocities scatter by 110.2 km/s against a mean epoch error of 15.8 km/s (more than 3 times), so the systemic velocity is unknown and a speed claim cannot rest on -136.5 km/s. |

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 1 object gets a correction or a credit to earlier catalogue entries, with its status unchanged.

Machine-readable copy: `tables/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `2620621956907109888` | Gaia DR4 2620621956907109888 | Gold Discovery | Zhang et al. (2025) list it as a hot subdwarf candidate (confidence 0.68). Its temperature of about 8,500 K and its distance of about 4 kpc fit a blue horizontal-branch star instead, so the speed stands. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the Two Micron All Sky Survey; the Zwicky Transient Facility; the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the AAVSO International Variable Star Index (VSX); the Sloan Digital Sky Survey; the All-Sky Automated Survey for Supernovae; the Multiple Star Catalog (Tokovinin). Earlier designations and papers for individual objects are credited in the tables and notes above.
