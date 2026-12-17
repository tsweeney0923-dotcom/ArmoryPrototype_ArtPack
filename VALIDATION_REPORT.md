# ArtPack Integration Validation

## Scope and API reference

This integration targets ArmoryThemeAPI v1 from ArmoryPrototype PR #10, head `ecd3d44f730a88d79c1d7de3634cff63f986ddca` (`feature/universal-theme-registration`) as inspected on 2026-12-17. The core repository was not modified.

## Artwork audit

- Found 14 Settings panel images: one Dark Obsidian panel and 13 Modern Armory/city panels.
- Found circle and square minimap images for all 13 Modern Armory/city IDs in both city-specific folders and the existing legacy flat folders. Registrations use the verified legacy flat paths.
- Found 14 additional Dark Obsidian PNG textures (including its Settings panel); those artwork files are preserved. Only the Settings panel is registered because it is the supported panel role needed here.
- Found four alternative city concept images: Darnassus, Ironforge, Orgrimmar, and Stormwind `AlternateCircleConcept.png`. These remain unregistered concept artwork.
- The repository contains 83 PNG artwork files. `ARTWORK_MANIFEST.md` inventories the exact paths.

## Validation results

- TOC declares `Dependencies: ArmoryPrototype` and loads `ThemeRegistration.lua`.
- Registration uses only `RegisterLegacyArtwork()` with API version 1 and preserves the 14 existing IDs. No palettes, theme metadata, race associations, default, SavedVariables, or core files are changed.
- All 14 Settings paths and 13 circle/square pairs are checked against the local filesystem by `scripts/validate_artwork.py`; missing registered files fail validation with their exact path.
- Lua 5.1 syntax and a mocked API registration run passed: 14 unique IDs, 14 Settings roles, and 13 circle/square pairs. TOC file/load-order checks and `git diff --check` passed.
- Core PR #10's API contract confirms the artwork-only legacy allowlist, roles `settings.background`, `minimap.border.circle`, and `minimap.border.square`, and that the core has no ArtPack dependency. The ArtPack remains optional for core.
- In-game behavior has **not** been verified in WoW Retail.

Run `python3 scripts/validate_artwork.py --write-manifest` before packaging. Follow `INSTALLATION.md` for install and Retail testing steps.
