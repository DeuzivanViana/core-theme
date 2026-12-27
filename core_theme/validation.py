"""Checks on the raw palette files, before anything is resolved.

`validate` returns every problem it finds, so one run is enough to fix them all.
"""
import re

HEX = re.compile(r"#[0-9A-F]{6}")
KEY = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
STYLES = {"italic", "bold", "underline", "strikethrough"}

BASE_KEYS = {"name": str, "slug": str, "description": str, "colors": dict, "roles": dict}
ROLE_GROUPS = {"syntax": dict, "diagnostic": dict, "git": dict, "ui": dict}
FAMILY_KEYS = {"order": int, "title": str, "description": str, "themes": dict}
FAMILY_OPTIONS = {"preview": str, "plain": bool, "brackets": list, "roles": dict}
THEME_KEYS = {"label": str, "colors": dict}


def check_keys(where: str, data: object, required: dict, optional: dict | None = None) -> list[str]:
    """Missing, unknown and wrongly typed keys of one JSON object."""
    if not isinstance(data, dict):
        return [f"{where}: must be an object"]
    known = {**required, **(optional or {})}
    errors = [f"{where}: missing `{key}`" for key in required if key not in data]
    for key, value in data.items():
        if key not in known:
            errors.append(f"{where}: unknown key `{key}`")
        elif type(value) is not known[key]:
            errors.append(f"{where}: `{key}` must be of type {known[key].__name__}")
    return errors


def check_colors(where: str, colors: dict) -> list[str]:
    return [f"{where}: color `{name}` must look like #0A1B2C (uppercase), not {value!r}"
            for name, value in colors.items() if not isinstance(value, str) or not HEX.fullmatch(value)]


def check_roles(where: str, roles: dict) -> list[str]:
    """Shape of each role: a color name, or [color name, style] for syntax roles."""
    errors = []
    for group, entries in roles.items():
        for role, value in entries.items():
            if group != "syntax":
                valid = isinstance(value, str)
            else:
                valid = (isinstance(value, list) and len(value) == 2 and all(isinstance(v, str) for v in value)
                         and set(value[1].split()) <= STYLES)
            if not valid:
                expected = '["color", "style"]' if group == "syntax" else '"color"'
                errors.append(f"{where}: role `{group}.{role}` must be {expected}")
    return errors


def role_colors(roles: dict) -> dict[str, str]:
    """Role -> name of the palette color it uses."""
    return {f"{group}.{role}": value[0] if group == "syntax" else value
            for group, entries in roles.items() for role, value in entries.items()}


def validate_base(base: dict) -> list[str]:
    where = "base.json"
    if errors := check_keys(where, base, BASE_KEYS):
        return errors
    if errors := check_keys(f"{where} > roles", base["roles"], ROLE_GROUPS):
        return errors
    if errors := check_colors(where, base["colors"]) + check_roles(where, base["roles"]):
        return errors
    return [f"{where}: role `{role}` uses the unknown color `{color}`"
            for role, color in role_colors(base["roles"]).items() if color not in base["colors"]]


def validate_family(where: str, family: dict, base: dict) -> list[str]:
    if errors := check_keys(where, family, FAMILY_KEYS, FAMILY_OPTIONS):
        return errors
    roles, brackets = family.get("roles", {}), family.get("brackets", [])
    if errors := check_keys(f"{where} > roles", roles, {}, ROLE_GROUPS) + [
            error for key, theme in family["themes"].items()
            for error in check_keys(f"{where} > {key}", theme, THEME_KEYS)]:
        return errors
    if errors := check_roles(where, roles):
        return errors

    errors = [f"{where}: unknown role `{group}.{role}`"
              for group, entries in roles.items() for role in entries if role not in base["roles"][group]]
    if not family["themes"]:
        errors.append(f"{where}: `themes` is empty")
    if len(brackets) not in (0, 3) or not all(isinstance(color, str) for color in brackets):
        return [*errors, f"{where}: `brackets` must list 3 color names"]

    used = {**role_colors(roles), **{f"brackets[{i}]": color for i, color in enumerate(brackets)}}
    for key, theme in family["themes"].items():
        place = f"{where} > {key}"
        available = {*base["colors"], *theme["colors"]}
        if not KEY.fullmatch(key):
            errors.append(f"{place}: theme names use lowercase letters, digits and dashes")
        errors += check_colors(place, theme["colors"])
        errors += [f"{place}: `{user}` uses the unknown color `{color}`"
                   for user, color in used.items() if color not in available]
        errors += [f"{place}: color `{color}` is not in base.json and no role uses it"
                   for color in theme["colors"] if color not in base["colors"] and color not in used.values()]
    return errors


def validate(base: dict, families: dict[str, dict], reserved: str) -> list[str]:
    """Every problem in the palette files. `reserved` is the key of the base theme."""
    if errors := validate_base(base):
        return errors
    if errors := [error for key, family in families.items()
                  for error in validate_family(f"{key}.json", family, base)]:
        return errors

    errors, orders, owners = [], {}, {reserved: "base.json"}
    for key, family in families.items():
        where, order = f"{key}.json", family["order"]
        if order in orders:
            errors.append(f"{where}: `order` {order} is already used by {orders[order]}")
        orders.setdefault(order, where)
        for theme in family["themes"]:
            if theme in owners:
                errors.append(f"{where}: theme `{theme}` already exists in {owners[theme]}")
            owners.setdefault(theme, where)
    return errors
