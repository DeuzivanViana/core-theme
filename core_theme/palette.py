"""Load the files in palettes/ and resolve them into complete, ready-to-render themes.

Targets only ever see `Palette`, `Family` and `Theme`, so none of them needs to know how themes inherit.
"""
import json
from pathlib import Path

from .theme import Family, Theme
from .validation import validate

PALETTES = Path(__file__).resolve().parent.parent / "palettes"
BASE = "default"


class PaletteError(Exception):
    """The palette files cannot be used; the message lists every problem."""


def unique_keys(pairs: list[tuple[str, object]]) -> dict:
    """JSON silently keeps the last of two equal keys; refuse them instead."""
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"`{key}` appears twice in the same object")
        result[key] = value
    return result


def read(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    except FileNotFoundError:
        raise PaletteError(f"{path.name}: file not found in {path.parent}") from None
    except ValueError as error:
        raise PaletteError(f"{path.name}: {error}") from None


class Palette:
    """The base palette plus every family, already validated."""

    def __init__(self, base: dict, families: dict[str, dict]):
        """`families` maps each family key to the content of its file, in any order."""
        if errors := validate(base, families, BASE):
            raise PaletteError("\n".join(errors))
        self.name: str = base["name"]
        self.slug: str = base["slug"]
        self.description: str = base["description"]
        self.families: list[Family] = []
        self.base = Theme(BASE, self.slug, self.name, None, base["colors"], {}, base["roles"])
        self.themes: dict[str, Theme] = {BASE: self.base}   # by key, the base one first
        for key, data in sorted(families.items(), key=lambda item: item[1]["order"]):
            self._add_family(key, data)

    @classmethod
    def load(cls, folder: Path = PALETTES) -> "Palette":
        """Read base.json and every other .json file in the folder, one per family."""
        base = read(folder / "base.json")
        return cls(base, {path.stem: read(path) for path in sorted(folder.glob("*.json")) if path.stem != "base"})

    def _add_family(self, key: str, data: dict) -> None:
        family = Family(
            key=key,
            title=data["title"],
            description=data["description"],
            preview=data.get("preview", key),
            plain=data.get("plain", False),
            brackets=tuple(data.get("brackets", ())),
            roles=data.get("roles", {}),
        )
        self.families.append(family)
        roles = {group: {**entries, **family.roles.get(group, {})} for group, entries in self.base.roles.items()}
        for theme, values in data["themes"].items():
            self.themes[theme] = Theme(
                key=theme,
                slug=f"{self.slug}-{theme}",
                label=f"{self.name} {values['label']}",
                family=family,
                colors={**self.base.colors, **values["colors"]},
                overrides=values["colors"],
                roles=roles,
            )
