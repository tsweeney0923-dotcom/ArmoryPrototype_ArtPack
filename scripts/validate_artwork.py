#!/usr/bin/env python3
"""Validate ArtPack v1 registrations and optionally refresh the artwork manifest."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEMES = ROOT / "Textures" / "Themes"
REGISTRATION = ROOT / "ThemeRegistration.lua"
MANIFEST = ROOT / "ARTWORK_MANIFEST.md"

EXPECTED_IDS = (
    "modernarmory",
    "darkobsidian",
    "stormwind",
    "ironforge",
    "darnassus",
    "gnomeregan",
    "exodar",
    "gilneas",
    "orgrimmar",
    "darkspear",
    "thunderbluff",
    "undercity",
    "silvermoon",
    "bilgewater",
)


def build_manifest(paths: list[Path]) -> str:
    lines = [
        "# ArtPack Artwork Manifest",
        "",
        "Generated from the PNG files present in `Textures/Themes/`.",
        "The validator checks registered paths before package creation.",
        "",
        f"**Verified artwork files:** {len(paths)} PNG files.",
        "",
    ]
    for path in paths:
        relative = path.relative_to(ROOT).as_posix()
        lines.append(f"- `{relative}`")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write-manifest",
        action="store_true",
        help="write the sorted inventory of PNG assets to ARTWORK_MANIFEST.md",
    )
    args = parser.parse_args()

    errors: list[str] = []
    if not REGISTRATION.is_file():
        errors.append("ThemeRegistration.lua is missing.")
        source = ""
    else:
        source = REGISTRATION.read_text(encoding="utf-8")

    records = re.findall(r"\{\s*id\s*=\s*'([^']+)'([^{}]*)\}", source)
    ids = [theme_id for theme_id, _ in records]
    if len(ids) != len(set(ids)):
        errors.append("ThemeRegistration.lua contains duplicate theme IDs.")
    if set(ids) != set(EXPECTED_IDS) or len(ids) != len(EXPECTED_IDS):
        errors.append(
            "Theme IDs do not exactly match the 14 reserved IDs: "
            + ", ".join(ids)
        )

    referenced: list[Path] = []
    for theme_id, body in records:
        fields = dict(re.findall(r"\b(settings|circle|square)\s*=\s*'([^']+)'", body))
        if "settings" not in fields:
            errors.append(f"{theme_id}: Settings panel path is missing.")
            continue
        if theme_id != "darkobsidian" and not {"circle", "square"} <= fields.keys():
            errors.append(f"{theme_id}: circle/square minimap path is missing.")
        if theme_id == "darkobsidian" and ({"circle", "square"} & fields.keys()):
            errors.append("darkobsidian: unexpected minimap registration.")

        for role, relative_path in fields.items():
            if not relative_path.endswith(".png") or ".." in Path(relative_path).parts:
                errors.append(f"{theme_id} {role}: unsafe or unsupported path {relative_path!r}.")
                continue
            asset = THEMES / relative_path
            referenced.append(asset)
            if not asset.is_file():
                errors.append(
                    f"{theme_id} {role}: missing asset "
                    f"{asset.relative_to(ROOT).as_posix()}."
                )

    assets = sorted(THEMES.rglob("*.png"))
    if not assets:
        errors.append("No PNG artwork was found under Textures/Themes/.")
    if args.write_manifest and not errors:
        MANIFEST.write_text(build_manifest(assets), encoding="utf-8")

    if errors:
        print("ArtPack validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    settings_count = len(records)
    minimap_count = sum(1 for theme_id in ids if theme_id != "darkobsidian")
    print(
        f"ArtPack validation passed: {settings_count} Settings panels, "
        f"{minimap_count} circle/square minimap pairs, "
        f"{len(referenced)} registered texture paths, "
        f"{len(assets)} artwork PNG files."
    )
    if args.write_manifest:
        print("Updated ARTWORK_MANIFEST.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
