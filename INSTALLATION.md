# Installation and Retail Testing

## Install

1. Install ArmoryPrototype from the PR #10 branch, `feature/universal-theme-registration`, or from a release that includes ArmoryThemeAPI v1.
2. Install this addon as `Interface/AddOns/ArmoryPrototype_ArtPack/`, keeping its `Textures/` directory intact.
3. Enable both **Armory Prototype** and **Armory Prototype Art Pack** in the WoW AddOns list, then reload the UI.
4. Open Armory's Settings > Appearance > Themes and choose a theme explicitly. The ArtPack does not change the default or automatically select a theme.

The ArtPack declares ArmoryPrototype as a dependency, so it will not load without the core addon. ArmoryPrototype itself does not depend on the ArtPack and remains usable without it.

## Validate before packaging

From the ArtPack repository root, run:

```sh
python3 scripts/validate_artwork.py --write-manifest
```

The command fails with the missing registered asset path if a referenced file is absent. Do not package the addon when validation fails. The command also refreshes `ARTWORK_MANIFEST.md` from the PNG files currently present.

## Retail test checklist

- Enable ArmoryPrototype by itself; confirm the default remains Modern Armory.
- Enable the ArtPack and confirm all 14 legacy themes are available in the selector.
- Select each Settings panel theme and verify its artwork renders.
- Verify circle and square minimap borders for Modern Armory and each of the 12 city themes.
- Confirm Dark Obsidian has its Settings artwork and that its other artwork remains intact.
- Disable the ArtPack and reload; confirm ArmoryPrototype still loads and no theme is selected automatically.
- Re-enable the ArtPack and verify saved theme/profile choices remain unchanged.

Static validation does not establish in-game rendering. Test these steps in the current WoW Retail client before release.
