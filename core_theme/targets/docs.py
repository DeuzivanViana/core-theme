"""docs/PALETTE.md: every color, its contrast and which color paints each element."""
from ..color import contrast
from ..palette import BASE, Palette, Theme

GROUPS = {
    "Backgrounds (layers, darkest to lightest)": [
        ("bg_dim", "Shadows; inactive windows with `dim_inactive` (Neovim)"),
        ("bg", "Main background: editor, sidebar, tabs, status bar, terminal"),
        ("bg_1", "Surface: cursor line, inputs, hovers, floating windows, VS Code suggest widget"),
        ("bg_2", "Raised: Neovim completion menu, focused list item, widget titles"),
        ("bg_3", "Hover/selection inside menus, secondary buttons"),
        ("bg_4", "Text selection, float borders, active indent guides, Neovim window separators"),
        ("border", "Dividers between VS Code panels"),
        ("line_nr", "Line numbers"),
    ],
    "Text": [
        ("fg", "Main text, variables"),
        ("fg_1", "Secondary text: menus, general UI"),
        ("fg_2", "Muted text: sidebar, current line number, blockquotes"),
        ("fg_3", "Subtle text: comments, inactive tabs, inlay hints"),
    ],
    "Accents": [
        ("teal", "UI accent (active tab, badges, buttons, matches, normal mode); hints"),
        ("cyan", "Keywords, control flow, operators, punctuation, headings"),
        ("blue", "Functions and methods; info; git modified"),
        ("purple", "Declarations (const, let, fn, class), attributes, decorators"),
        ("pink", "Booleans, language constants (null, nil, None), regex, escapes"),
        ("red", "Properties, keys (JSON/YAML), HTML tags, modules; error; git deleted"),
        ("orange", "Numbers, type parameters, CSS ids; git conflict"),
        ("yellow", "Types, classes, interfaces, components; warning; search"),
        ("green", "Strings; git added; success"),
        ("steel", "self/this, enum members, readonly properties, CSS properties"),
        ("gold", "Cursor"),
    ],
    "Bright variants (terminal ANSI 8-15)": [
        ("bright_red", "ANSI 9"), ("bright_green", "ANSI 10"), ("bright_yellow", "ANSI 11"),
        ("bright_blue", "ANSI 12"), ("bright_purple", "ANSI 13"), ("bright_cyan", "ANSI 14"),
        ("white", "ANSI 15"),
    ],
}

ROLE_DESC = {
    "comment": "Comments", "keyword": "Keywords (`new`, `in`, `typeof`)",
    "control": "Control flow (`if`, `for`, `return`, `import`)",
    "storage": "Declarations (`const`, `let`, `function`, `class`, `def`, `fn`)",
    "operator": "Operators", "punctuation": "Punctuation and delimiters",
    "function": "Functions and methods (definition and call)", "type": "Types, classes, interfaces, structs",
    "property": "Properties / fields", "key": "Object keys, JSON, YAML, TOML",
    "tag": "HTML/XML tags", "module": "Namespaces, modules, packages", "attribute": "HTML attributes",
    "decorator": "Decorators, annotations, macros", "string": "Strings", "number": "Numbers",
    "type_param": "Type parameters / generics", "boolean": "`true` / `false`",
    "constant": "Language constants (`null`, `nil`, `None`)", "regex": "Regular expressions",
    "escape": "Escapes (`\\n`, `&amp;`)", "self": "`self` / `this`", "enum_member": "Enum members, constants",
    "readonly": "Readonly properties", "variable": "Variables", "parameter": "Parameters",
    "heading": "Headings (Markdown)", "link": "Links",
}


def short(palette: Palette, theme: Theme) -> str:
    """Theme label without the project name: "Black", "IR Frost"."""
    return theme.label.removeprefix(palette.name).strip()


def base_section(palette: Palette) -> list[str]:
    """The base palette: colors, contrast and roles."""
    C, R = palette.themes[BASE].colors, palette.themes[BASE].roles
    out = [f"# {palette.name} Theme palette", "", palette.description, "",
           "Single source: `palette.json`. Every port is generated from it, so the same roles use the same colors "
           "in every editor and terminal.", "",
           f"Contrast is measured against the `bg` background ({C['bg']}), per WCAG (4.5:1 = AA for text).", ""]
    for title, items in GROUPS.items():
        out += [f"## {title}", "", "| Name | Hex | Contrast | Used for |", "|---|---|---|---|"]
        for name, use in items:
            ratio = contrast(C[name], C["bg"])
            out.append(f"| `{name}` | `{C[name]}` | {ratio:.1f}:1 | {use} |")
        out.append("")

    out += ["## Syntax roles", "", "| Role | Color | Hex | Style | What it paints |", "|---|---|---|---|---|"]
    for role, (col, style) in R["syntax"].items():
        out.append(f"| `{role}` | `{col}` | `{C[col]}` | {style or '—'} | {ROLE_DESC.get(role, '')} |")
    out += ["", "## Diagnostics", "", "| Level | Color | Hex |", "|---|---|---|"]
    out += [f"| {k} | `{v}` | `{C[v]}` |" for k, v in R["diagnostic"].items()]
    out += ["", "## Git", "", "| State | Color | Hex |", "|---|---|---|"]
    out += [f"| {k} | `{v}` | `{C[v]}` |" for k, v in R["git"].items()]
    out += ["", "## UI rules", "",
            "- **One background**: editor, sidebar, tabs, status bar and terminal all use `bg`. "
            "Areas are separated by borders, not by blocks of color.",
            "- **Elevation by layers**: the higher an element floats, the lighter its background (`bg_1` → `bg_2` → `bg_3`).",
            "- **One accent**: `teal` is the only highlight color of the UI. Every other color is for syntax or state.",
            "- **Translucent backgrounds**: diff, search and diagnostic backgrounds are the state color mixed into `bg` "
            "(alpha in VS Code, `blend()` in Neovim).",
            "- **Bracket pairs**: `yellow` → `purple` → `cyan`, repeating (VS Code). In Neovim, rainbow-delimiters gets "
            "the same colors; set its highlight order to `RainbowDelimiterYellow`, `RainbowDelimiterViolet`, "
            "`RainbowDelimiterCyan` to match.",
            "- **Modes (Neovim)**: normal `teal`, insert `green`, visual `purple`, replace `red`, command `yellow`, terminal `cyan`.",
            ""]
    return out


def black_section(palette: Palette, themes: list[Theme]) -> list[str]:
    C, theme = palette.themes[BASE].colors, themes[0]
    out = ["## Black variant (VS Code: Core Black · Neovim: core-theme-black)", "",
            "Available in both editors. Same palette and same roles; only the background layers move one step down, "
            "so the background is pure black. The distance between layers is kept, so the selection, the cursor line "
            "and floating windows remain distinguishable.", "",
            "| Name | Default | Black | Contrast of `fg_3` (comments) |", "|---|---|---|---|"]
    for k, v in theme.overrides.items():
        extra = f"{contrast(C['fg_3'], v):.1f}:1" if k in ("bg", "bg_1") else ""
        out.append(f"| `{k}` | `{C[k]}` | `{v}` | {extra} |")
    out += ["", "In Black, `bg_dim` is *lighter* than the background: with `dim_inactive = true`, "
            "unfocused windows turn charcoal (`#0A0A0A`) while the focused one stays black.", ""]
    return out


def tinted_section(palette: Palette, themes: list[Theme]) -> list[str]:
    C = palette.themes[BASE].colors
    out = ["## Tinted variants (VS Code: Core <Name> · Neovim: core-theme-<name>)", "",
            "Each one tints the background layers with a single hue and swaps the UI accent (`teal`, plus "
            "`bright_cyan` for hovers) for a color that matches it. `fg_3` (comments) is tinted too and kept at "
            "3.2:1 or more against `bg`. Syntax colors and roles are the same as the default theme.", "",
            "| Variant | `bg` | `bg_1` | `bg_4` (selection) | Accent | Comments | Contrast of comments |",
            "|---|---|---|---|---|---|---|"]
    for t in themes:
        o = t.overrides
        out.append(f"| {short(palette, t)} | `{o['bg']}` | `{o['bg_1']}` | `{o['bg_4']}` | `{o.get('teal', C['teal'])}` "
                   f"| `{o.get('fg_3', C['fg_3'])}` | {contrast(o.get('fg_3', C['fg_3']), o['bg']):.1f}:1 |")
    return [*out, ""]


def palette_section(palette: Palette, themes: list[Theme]) -> list[str]:
    out = ["## Black palettes (VS Code: Core <Name> · Neovim: core-theme-<name>)", "",
            "Pure black (`#000000`) or near-black backgrounds, each with its own syntax palette. The roles stay the "
            "same as the default theme (keywords use `cyan`, functions `blue`, types `yellow`, strings `green`, and "
            "so on); only the color behind each name changes. Every syntax color has 6:1 or more against `bg`, and "
            "comments 3.3:1 or more.", "",
            "| Variant | `bg` | Accent | keyword | function | storage | property | type | string | number | constant | Comments |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for t in themes:
        o = t.overrides
        cells = " | ".join(f"`{o[k]}`" for k in ("cyan", "blue", "purple", "red", "yellow", "green", "orange", "pink"))
        out.append(f"| {short(palette, t)} | `{o['bg']}` | `{o['teal']}` | {cells} | "
                   f"`{o['fg_3']}` ({contrast(o['fg_3'], o['bg']):.1f}:1) |")
    return [*out, ""]


def ir_section(palette: Palette, themes: list[Theme]) -> list[str]:
    out = ["## IR family (VS Code: Core IR <Name> · Neovim: core-theme-ir-<name>)", "",
            "Pure black background, cream text (`#F6F3E8`), gray comments "
            "and **no italics anywhere**. Each variant keeps the same lightness and saturation for every role and "
            "rotates the hues (in OKLCH), so the balance stays the same and only the colors change. Strings are kept "
            "vivid. Terminal and state colors (errors, git) are the same in all of them.", "",
            "These variants also change which color each role uses (`role_sets.ir` in palette.json):", "",
            "| Role | Palette key | | Role | Palette key |", "|---|---|---|---|---|",
            "| keyword, storage, tag | `ir_keyword` | | if/return/for | `ir_statement` |",
            "| function | `ir_func` | | type, module | `ir_type` |",
            "| property, self, attribute | `ir_ident` | | string | `ir_string` |",
            "| number | `ir_number` | | constant, boolean | `ir_const` |",
            "| decorator, regex | `ir_special` | | escape | `ir_delim` |", "",
            "| Variant | keyword | statement | function | type | property | string | number | constant |",
            "|---|---|---|---|---|---|---|---|---|"]
    for t in themes:
        o = t.overrides
        cells = " | ".join(f"`{o[k]}`" for k in ("ir_keyword", "ir_statement", "ir_func", "ir_type", "ir_ident",
                                                   "ir_string", "ir_number", "ir_const"))
        out.append(f"| {short(palette, t)} | {cells} |")
    return [*out, ""]


def own_syntax_table(palette: Palette, themes: list[Theme], prefix: str) -> list[str]:
    """One row per theme with the syntax colors named `<prefix>_*`, for families that define their own."""
    keys = ("keyword", "func", "type", "string", "number", "prop", "const", "special", "punct")
    out = ["| Variant | `bg` | " + " | ".join(keys) + " | Contrast of keyword | Contrast of comments |",
           "|" + "---|" * (len(keys) + 4)]
    for t in themes:
        cells = " | ".join(f"`{t.color(f'{prefix}_{k}')}`" for k in keys)
        keyword, comment = (contrast(t.role(role), t.color("bg")) for role in ("keyword", "comment"))
        out.append(f"| {short(palette, t)} | `{t.color('bg')}` | {cells} | {keyword:.1f}:1 | {comment:.1f}:1 |")
    return out


def blood_section(palette: Palette, themes: list[Theme]) -> list[str]:
    out = ["## Blood family (VS Code: Core Blood <Name> · Neovim: core-theme-blood-<name>)", "",
           "Blood red (`#DC1F3A`) over black, with bone and parchment neutrals and **no italics**. Blood and Blood "
           "Black share the same syntax colors; the others move the balance.", "",
           "The base red measures about 4:1 on these backgrounds, a little under AA for text. It is kept exact in "
           "Blood, Blood Black and Blood Bone; the other three use a brighter or softer red above 4.5:1. Errors use "
           "a different red from keywords, and hints are steel instead of the accent.", "",
           *own_syntax_table(palette, themes, "blood")]
    return [*out, ""]


def abyss_section(palette: Palette, themes: list[Theme]) -> list[str]:
    return ["## Abyss family (VS Code: Core Abyss <Name> · Neovim: core-theme-abyss-<name>)", "",
            "Ocean blue over black, with pearl text and **no italics**. Abyss and Abyss Black share the same syntax "
            "colors; the others move the balance. Every syntax color, comments included, has 4.5:1 or more against "
            "`bg`.", "",
            *own_syntax_table(palette, themes, "abyss"), ""]


FAMILY_SECTIONS = {
    "black": black_section,
    "tinted": tinted_section,
    "palette": palette_section,
    "ir": ir_section,
    "blood": blood_section,
    "abyss": abyss_section,
}


def render(palette: Palette, themes: list[Theme]) -> dict[str, str]:
    out = base_section(palette)
    for family, section in FAMILY_SECTIONS.items():
        members = [t for t in themes if t.family == family]
        if members:
            out += section(palette, members)
    return {"docs/PALETTE.md": "\n".join(out)}
