#!/usr/bin/env python3
"""Deterministic Indian historical calendar converter & genealogy math helper.

Converts traditional Indian archival calendar years (Kollam/M.E., Vikram Samvat,
Saka, Bengali San, Fasli North/South, Nanakshahi, Hijri) <-> Gregorian CE ranges,
prints honest ancestor-slot tables, and flags implausible parent/sibling age gaps.
"""

from __future__ import annotations

import argparse
import math


SOLAR_ERAS: dict[str, tuple[str, int, str]] = {
    # key: (label, offset_start_year, new_year_note)
    # where Gregorian range for era year Y is (Y + offset, Y + offset + 1)
    "me": ("Kollam Era / Malayalam Era (M.E.)", 824, "Starts ~Aug 15 (Chingam 1); Chingam–Dhanu = Y+824, Makaram–Karkidakam = Y+825"),
    "vs": ("Vikram Samvat (V.S.)", -57, "Starts ~Mar/Apr (Chaitra); Chaitra–Pausha = Y-57, Magha–Phalguna = Y-56"),
    "saka": ("Saka / Shalivahana Era", 78, "Starts ~Mar 22 (Chaitra 1); Chaitra–Pausha = Y+78, Jan–Mar = Y+79"),
    "bs": ("Bengali San / Bangabda (B.S.)", 593, "Starts ~Apr 14 (Boishakh 1); Apr–Dec = Y+593, Jan–Apr = Y+594"),
    "fasli-north": ("Fasli Era (North India / UP / Bihar / Bengal)", 592, "Revenue year; approximate Gregorian overlap Y+592 to Y+593"),
    "fasli-south": ("Fasli Era (Deccan / Madras / Bombay)", 590, "Starts July 1; July–Dec = Y+590, Jan–June = Y+591"),
    "ns": ("Nanakshahi Era", 1468, "Starts Mar 14 (Chet 1, 1469 CE); Mar–Dec = Y+1468, Jan–Mar = Y+1469"),
}


def era_to_ce(era: str, year: int) -> tuple[int, int, str]:
    key = era.lower()
    if key == "ah":
        # Hijri lunar year (~354.367 days) -> Gregorian CE approximation
        approx = 621.57 + (year - 1) * 0.970224
        lo = math.floor(approx)
        hi = math.ceil(approx + 0.970224)
        return (
            lo,
            hi,
            "Hijri (A.H., lunar 354-day year): verify exact day/month against a Hijri-Gregorian table (±1 yr boundary).",
        )
    if key not in SOLAR_ERAS:
        valid = ", ".join(sorted([*SOLAR_ERAS.keys(), "ah"]))
        raise ValueError(f"Unknown era '{era}'. Choose from: {valid}")
    label, offset, note = SOLAR_ERAS[key]
    return year + offset, year + offset + 1, f"{label}: {note}"


def ce_to_era(era: str, ce_year: int) -> tuple[int, int, str]:
    key = era.lower()
    if key == "ah":
        approx = (ce_year - 621.57) / 0.970224 + 1
        lo = math.floor(approx)
        hi = math.ceil(approx + 1.03)
        return (
            lo,
            hi,
            "Hijri (A.H., lunar): one Gregorian year overlaps two Hijri years; verify exact month.",
        )
    if key not in SOLAR_ERAS:
        valid = ", ".join(sorted([*SOLAR_ERAS.keys(), "ah"]))
        raise ValueError(f"Unknown era '{era}'. Choose from: {valid}")
    label, offset, note = SOLAR_ERAS[key]
    return ce_year - offset - 1, ce_year - offset, f"{label}: {note}"


def check_gap(older_age: int, younger_age: int) -> str:
    diff = older_age - younger_age
    if diff < 0:
        return (
            f"IMPOSSIBLE as parent->child (gap {diff} yrs): older person is younger than supposed child. "
            "Check clerk swap, frozen electoral-roll age, or namesake conflation."
        )
    if diff < 15:
        return (
            f"UNLIKELY as parent->child (gap {diff} yrs < 15): on Indian electoral rolls, a co-resident woman "
            "printed as 'father = X' with <15 yr gap is almost always X's WIFE (clerk default-code error) or peer."
        )
    if diff > 55:
        return (
            f"CAUTION (gap {diff} yrs > 55): rare for mother->child; possible for older father/remarriage, "
            "but test grandparent->grandchild or two-generation namesake hypothesis."
        )
    return (
        f"PLAUSIBLE parent->child age gap ({diff} yrs). Remember: Indian electoral-roll ages are often frozen "
        "at first enrollment — corroborate with school, service, land, or civil records."
    )


def generation_table(self_birth_year: int, depth: int = 8, step: int = 28) -> str:
    lines = [
        f"Generational Ancestor Slot Table (Gen 1 born ~{self_birth_year}, ~{step} yrs/gen)",
        "| Gen | Relation | Approx. Era | Slots in Gen | Cumulative Ancestors |",
        "|---|---|---|---:|---:|",
    ]
    cumulative = 0
    labels = {
        1: "Self (Researcher)",
        2: "Parents",
        3: "Grandparents",
        4: "Great-grandparents",
    }
    for gen in range(1, depth + 1):
        slots = 1 if gen == 1 else 2 ** (gen - 1)
        if gen > 1:
            cumulative += slots
        yr = self_birth_year - (gen - 1) * step
        label = labels.get(gen, f"{gen - 3}x Great-grandparents")
        lines.append(f"| {gen} | {label} | c. {yr - 10}–{yr + 10} | {slots} | {cumulative} |")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_to_ce = sub.add_parser("to-ce", help="Convert Indian era year to Gregorian CE range")
    p_to_ce.add_argument("--era", required=True, choices=sorted([*SOLAR_ERAS.keys(), "ah"]))
    p_to_ce.add_argument("--year", required=True, type=int)

    p_from_ce = sub.add_parser("from-ce", help="Convert Gregorian CE year to Indian era range")
    p_from_ce.add_argument("--era", required=True, choices=sorted([*SOLAR_ERAS.keys(), "ah"]))
    p_from_ce.add_argument("--year", required=True, type=int)

    p_gen = sub.add_parser("generations", help="Print honest generational ancestor-slot table")
    p_gen.add_argument("--birth-year", type=int, default=1995, help="Researcher's approximate birth year")
    p_gen.add_argument("--depth", type=int, default=8, help="Number of generations (default 8)")
    p_gen.add_argument("--step", type=int, default=28, help="Average years per generation (default 28)")

    p_gap = sub.add_parser("check-gap", help="Check parent->child plausibility from printed ages")
    p_gap.add_argument("--older", required=True, type=int, help="Printed age of alleged parent")
    p_gap.add_argument("--younger", required=True, type=int, help="Printed age of alleged child")

    args = parser.parse_args()
    if args.cmd == "to-ce":
        lo, hi, note = era_to_ce(args.era, args.year)
        print(f"{args.era.upper()} {args.year} -> {lo}–{hi} CE")
        print(note)
    elif args.cmd == "from-ce":
        lo, hi, note = ce_to_era(args.era, args.year)
        print(f"{args.year} CE -> {args.era.upper()} {lo}–{hi}")
        print(note)
    elif args.cmd == "generations":
        print(generation_table(args.birth_year, depth=args.depth, step=args.step))
    elif args.cmd == "check-gap":
        print(check_gap(args.older, args.younger))


if __name__ == "__main__":
    main()
