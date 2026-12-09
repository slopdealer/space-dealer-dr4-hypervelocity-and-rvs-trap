#!/usr/bin/env python3
"""Standalone pure-stdlib verification suite for Space Dealer Study AS-037 (16 checks).
Requires only Python 3 standard library (zero external packages)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import statistics
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent

FORBIDDEN_PATTERNS = [
    r"\u2014",
    r" -- ",
    r"\b" + "r" + "tx" + r"\b",
    r"\b" + "40" + "70" + r"\b",
    r"\b" + "nvi" + "dia" + r"\b",
    r"\b" + "vr" + "am" + r"\b",
    r"\b" + "cu" + "da" + r"\b",
    r"\b" + "work" + "station" + r"\b",
    r"paid " + "api",
    r"api " + "spend",
    r"\$0\." + "00",
    r"local " + "gpu",
    r"\b16 " + "gb\b",
    r"\b" + "py" + "torch" + r"\b",
    r"torch\." + "bmm",
    r"astro" + "core",
    r"astro" + "guard",
    r"gpu" + "ceratops",
    r"weird" + "zone",
    r"day-" + "4",
    r"h:\\proj" + "ects",
    r"c:\\us" + "ers",
    r"app" + "data",
    r"/opt/" + "zkgolf",
]


def check(name: str, ok: bool, detail: str, results: list) -> None:
    results.append((name, bool(ok), detail))
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: {detail}")


def read_csv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def fval(s: str | None) -> float:
    if s is None or s.strip() == "":
        return float("nan")
    try:
        return float(s)
    except ValueError:
        return float("nan")


def png_dims(p: Path) -> tuple[int, int]:
    b = p.read_bytes()
    assert b[:8] == b"\x89PNG\r\n\x1a\n"
    return struct.unpack(">II", b[16:24])


def main() -> int:
    results: list[tuple[str, bool, str]] = []

    # 01. Required files present
    req = [
        "README.md", ".zenodo.json", "CITATION.cff", "LICENSE", "manifest.json",
        "verify_as037.py",
        "tables/gold12_hypervelocity_stars.csv",
        "tables/as037_unbound_hvs_40_catalog.csv",
        "tables/as037_faint_rvs_false_hvs_audit.csv",
        "tables/as037_rvs_trap_cohort_summary.csv",
        "figures/fig1_faint_rvs_solar_apex_trap_and_sdss_proof.png",
        "figures/fig2_unbound_hvs_escape_curve_and_3d_orbits.png",
        "figures/gold12_hypervelocity_cutout_sheet.png",
    ]
    missing = [r for r in req if not (ROOT / r).is_file()]
    check("01_required_files", len(missing) == 0, f"{len(req) - len(missing)}/{len(req)} present (missing={missing})", results)

    # 02. Manifest SHA-256 integrity
    mf = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    bad_hash = []
    for entry in mf.get("files", []):
        fp = ROOT / entry["path"]
        if not fp.is_file():
            bad_hash.append(f"{entry['path']}:missing")
            continue
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        if got != entry["sha256"]:
            bad_hash.append(f"{entry['path']}:mismatch")
    check("02_manifest_sha256", len(bad_hash) == 0 and len(mf.get("files", [])) >= 12,
          f"{len(mf.get('files', []))} files verified (bad={bad_hash})", results)

    # 03. High-resolution 300-DPI PNG figures
    fig_ok = True
    fig_info = []
    for rel in (
        "figures/fig1_faint_rvs_solar_apex_trap_and_sdss_proof.png",
        "figures/fig2_unbound_hvs_escape_curve_and_3d_orbits.png",
        "figures/gold12_hypervelocity_cutout_sheet.png",
    ):
        p = ROOT / rel
        w, h = png_dims(p)
        sz = p.stat().st_size
        fig_info.append(f"{p.name}={w}x{h} ({sz // 1024}KB)")
        if w < 3000 or h < 1600 or sz < 250_000:
            fig_ok = False
    check("03_figures_highres", fig_ok, "; ".join(fig_info), results)

    # 04. Archive-wide |RV|>450 trap cohort summary & Solar-Apex/Antapex dipoles
    sm = {r["cohort"]: r for r in read_csv("tables/as037_rvs_trap_cohort_summary.csv")}
    r_full = sm["Full_Gaia_DR4_All_RV_gt_450"]
    r_ub = sm["AllSky_Ultraclean_Unbound_All_RV450"]
    r_pos = sm["AllSky_Ultraclean_POS_RV450_vGC_gt_700"]
    r_neg = sm["AllSky_Ultraclean_NEG_RV450_vGC_gt_700"]
    ok_sum = (
        int(r_full["n_stars"]) == 388522 and fval(r_full["pct_g_gt_15"]) > 98.5
        and int(r_ub["n_stars"]) == 22548 and fval(r_ub["pct_snr_lt_6"]) > 99.5 and fval(r_ub["pct_vtan_lt_100"]) > 90.0
        and fval(r_pos["apex_to_antapex_ratio"]) > 25.0 and fval(r_neg["pct_l_210_330_antapex"]) > 40.0
    )
    check("04_allsky_rvs_trap_dipoles", ok_sum,
          f"Full={r_full['n_stars']} ({r_full['pct_g_gt_15']}% G>=15); AllSky UB={r_ub['n_stars']} ({r_ub['pct_snr_lt_6']}% S/N<6); Apex dipole={r_pos['apex_to_antapex_ratio']}:1", results)

    # 05. Targeted Solar-Apex wedge 21-star audit (20/21 G>15, 18/21 v_tan<100, 21/21 l in [50,130])
    trap = read_csv("tables/as037_faint_rvs_false_hvs_audit.csv")
    w21 = [r for r in trap if r["audit_cohort"] == "SCOUT_W2_SOLAR_APEX_21"]
    n_g15 = sum(1 for r in w21 if fval(r["phot_g_mean_mag"]) > 15.0)
    n_vt100 = sum(1 for r in w21 if fval(r["v_tan_kms"]) < 100.0)
    n_l50 = sum(1 for r in w21 if 50.0 <= fval(r["l"]) <= 130.0)
    med_snr = statistics.median(fval(r["rv_expected_sig_to_noise"]) for r in w21)
    max_snr = max(fval(r["rv_expected_sig_to_noise"]) for r in w21)
    check("05_wedge21_trap_invariants",
          len(w21) == 21 and n_g15 == 20 and n_vt100 == 18 and n_l50 == 21 and 3.6 <= med_snr <= 3.8 and max_snr <= 5.7,
          f"N={len(w21)}, G>15={n_g15}/21 (95.2%), v_tan<100={n_vt100}/21 (85.7%), l in [50,130]={n_l50}/21, med_SNR={med_snr:.2f}", results)

    # 06. Live SDSS DR18 spectroscopic refutation (22/22 = 100% refuted at 32-144 sigma)
    kills = [r for r in trap if r["sdss_matched"].strip().lower() == "true"]
    min_sig_q = min(fval(r["sigma_combined_quad"]) for r in kills)
    max_sig_q = max(fval(r["sigma_combined_quad"]) for r in kills)
    max_drv = max(abs(fval(r["delta_rv_kms"])) for r in kills)
    k_by_id = {int(r["source_id"]): r for r in kills}
    bm_ok = (
        1252403912234756352 in k_by_id
        and 570.0 < fval(k_by_id[1252403912234756352]["radial_velocity"]) < 580.0
        and -55.0 < fval(k_by_id[1252403912234756352]["sdss_rv_kms"]) < -42.0
        and fval(k_by_id[1252403912234756352]["sigma_vs_gaia_err"]) > 45.0
    )
    check("06_sdss_dr18_22of22_kills",
          len(kills) == 22 and min_sig_q >= 32.0 and max_sig_q >= 140.0 and max_drv >= 1020.0 and bm_ok,
          f"22/22 refuted: sig_quad={min_sig_q:.1f}-{max_sig_q:.1f}, max |dRV|={max_drv:.1f} km/s; 125240...6352 Gaia-err sig={fval(k_by_id[1252403912234756352]['sigma_vs_gaia_err']):.1f}", results)

    # 07. Bright G < 15 low-SNR SDSS kill proves S/N >= 6 rule (DR4 2506691455390209152)
    r_br = k_by_id.get(2506691455390209152)
    br_ok = (
        r_br is not None and fval(r_br["phot_g_mean_mag"]) < 15.0
        and fval(r_br["rv_expected_sig_to_noise"]) < 4.0
        and fval(r_br["sigma_combined_quad"]) > 85.0
    )
    check("07_bright_g14p95_lowsnr_kill", br_ok,
          f"2506691455390209152: G={fval(r_br['phot_g_mean_mag']):.2f}, S/N={fval(r_br['rv_expected_sig_to_noise']):.2f}, sig={fval(r_br['sigma_combined_quad']):.1f}" if r_br else "missing", results)

    # 08. Complete 47-star genuine non-trap HVS catalog integrity & zero-point audit
    h47 = read_csv("tables/as037_unbound_hvs_40_catalog.csv")
    h_ids = {int(r["source_id"]) for r in h47}
    n_sw2 = sum(1 for r in h47 if r["cohort_source"] == "SCOUT_W2_39")
    n_allsky = sum(1 for r in h47 if r["cohort_source"] == "ALLSKY_RV450_BRIGHT_HVS")
    n_vtan500_zp = sum(1 for r in h47 if fval(r["v_tan_zp030"]) > 500.0)
    med_bias = statistics.median(fval(r["tentative_parallax_bias_mas"]) for r in h47 if not math.isnan(fval(r["tentative_parallax_bias_mas"])))
    check("08_hvs47_catalog_completeness",
          len(h47) == 47 and len(h_ids) == 47 and n_sw2 == 39 and n_allsky == 8 and n_vtan500_zp >= 30 and -0.065 <= med_bias <= -0.055,
          f"N={len(h47)} ({n_sw2} high-vtan + {n_allsky} all-sky high-SNR RV), v_tan(+0.03)>500={n_vtan500_zp}, med DR4 bias={med_bias:.4f} mas", results)

    # 09. Flagship all-ZP-immune inbound HVS (2106311133727343872) & bright outbound giant (1555978179311251200)
    h_by_id = {int(r["source_id"]): r for r in h47}
    r210 = h_by_id[2106311133727343872]
    r155 = h_by_id[1555978179311251200]
    ok_flag = (
        fval(r210["v_gc_zp030"]) > 630.0 and fval(r210["v_gc_dr4bias"]) > 540.0 and fval(r210["V_R_zp030"]) < -500.0
        and fval(r155["v_gc_zp030"]) > 520.0 and fval(r155["P_unbound_d19_r3d_zp030"]) > 0.85 and fval(r155["rv_expected_sig_to_noise"]) > 35.0
    )
    check("09_flagship_giant_survivors", ok_flag,
          f"210631: v_GC(+0.03)={r210['v_gc_zp030']}, DR4bias={r210['v_gc_dr4bias']}, V_R={r210['V_R_zp030']}; 155597: v_GC(+0.03)={r155['v_gc_zp030']}, P={r155['P_unbound_d19_r3d_zp030']}", results)

    # 10. Pure-astrometry vertical disk ejectees (2276849437345844864, 396652672308926336, 1418512459602588416) & GC Hills candidate (2264380258228486784)
    r227 = h_by_id[2276849437345844864]
    r396 = h_by_id[396652672308926336]
    r141 = h_by_id[1418512459602588416]
    r226 = h_by_id[2264380258228486784]
    ok_astr = (
        fval(r227["V_Z_zp030"]) > 450.0 and fval(r227["t_flight_myr"]) < 2.0 and fval(r227["P_unbound_rv0_d19_r3d_zp030"]) > 0.60
        and fval(r396["P_unbound_rv0_d19_r3d_zp030"]) > 0.60 and fval(r141["P_unbound_rv0_d19_r3d_zp030"]) > 0.50
        and fval(r226["r_min_gc_kpc"]) < 0.50 and fval(r226["R_cross_kpc"]) < 1.0
    )
    check("10_pure_astrometry_and_hills", ok_astr,
          f"227684 V_Z={r227['V_Z_zp030']} t={r227['t_flight_myr']}Myr; 396652 P={r396['P_unbound_rv0_d19_r3d_zp030']}; 141851 P={r141['P_unbound_rv0_d19_r3d_zp030']}; 226438 r_min={r226['r_min_gc_kpc']} kpc", results)

    # 11. Honest RVS boundary flagging on 2359440838109341568 & Du+2019 benchmark 4998248468230919936
    r235 = h_by_id[2359440838109341568]
    r499 = h_by_id[4998248468230919936]
    ok_hon = (
        r235["rvs_snr_caution"].strip().lower() == "true" and fval(r235["rv_expected_sig_to_noise"]) < 6.0
        and "Du2019" in r499["novelty_status"] and fval(r499["parallax_over_error"]) > 30.0
    )
    check("11_honest_caveats_and_benchmark", ok_hon,
          f"235944 rvs_snr_caution={r235['rvs_snr_caution']} (S/N={r235['rv_expected_sig_to_noise']}); 499824={r499['novelty_status']} (plx_snr={r499['parallax_over_error']})", results)

    # 12. Gold 12 schema, uniqueness, Sky Atlas columns, and 15-arcsec bright-neighbor isolation
    gold = read_csv("tables/gold12_hypervelocity_stars.csv")
    gids = {int(r["source_id"]) for r in gold}
    req_gcols = {"source_id", "ra", "dec", "designation", "headline", "layman_summary", "cutout_pixel_std", "gaia_n_5arcsec", "gaia_n_15arcsec_bright"}
    has_gcols = req_gcols.issubset(set(gold[0].keys())) if gold else False
    coords_ok = all(0.0 <= fval(r["ra"]) <= 360.0 and -90.0 <= fval(r["dec"]) <= 90.0 for r in gold)
    iso_ok = all(int(r["gaia_n_5arcsec"]) == 0 and int(r["gaia_n_15arcsec_bright"]) == 0 for r in gold)
    check("12_gold12_schema_and_isolation",
          len(gold) == 12 and len(gids) == 12 and has_gcols and coords_ok and iso_ok,
          f"rows={len(gold)}, unique={len(gids)}, 12/12 zero neighbors in 5\" & zero bright neighbors in 15\"", results)

    # 13. Gold 12 non-blank optical cutouts (pixel_std >= 20 >> 8.0 gate)
    min_std = min(fval(r["cutout_pixel_std"]) for r in gold)
    check("13_gold12_cutouts_nonblank", min_std >= 20.0,
          f"12/12 non-blank 30\"x30\" cutouts (min pixel_std={min_std:.2f} >= 8.0 gate)", results)

    # 14. Metadata files (.zenodo.json & CITATION.cff) valid and properly attributed
    zen = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    meta_ok = (
        zen.get("license") == "MIT"
        and zen["creators"][0]["name"] == "Russell, Sean"
        and "Slop Dealer Research Institute" in zen["creators"][0]["affiliation"]
        and "family-names: Russell" in cff
        and "given-names: Sean" in cff
        and "as-037" in cff
    )
    check("14_metadata_integrity", meta_ok, "Zenodo JSON and CITATION.cff valid for Sean Russell / AS-037", results)

    # 15. Strict LF line endings across all text files in publication pack
    crlf_files = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if b"\r" in p.read_bytes():
                crlf_files.append(p.relative_to(ROOT).as_posix())
    check("15_lf_line_endings", len(crlf_files) == 0, f"CRLF files={crlf_files}", results)

    # 16. Zero forbidden tokens / em-dashes / hardware or internal codename leaks across all pack text files
    leaks = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if p.name == "verify_as037.py":
                continue
            txt = p.read_text(encoding="utf-8")
            for pat in FORBIDDEN_PATTERNS:
                if re.search(pat, txt, flags=re.IGNORECASE):
                    leaks.append(f"{p.relative_to(ROOT).as_posix()}:{pat}")
    check("16_publication_hygiene", len(leaks) == 0, f"0 forbidden tokens across all pack files (leaks={leaks})", results)

    n_pass = sum(1 for _, ok, _ in results if ok)
    print(f"\nSUMMARY: {n_pass}/{len(results)} PASS")
    return 0 if n_pass == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
