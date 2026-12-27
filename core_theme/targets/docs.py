"""docs/PALETTE.md: every color, its contrast and which color paints each element."""
from ..color import contrast
from ..palette import Palette
from ..theme import Family, Theme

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

# Syntax roles shown in the table of each family.
FAMILY_ROLES = ("keyword", "control", "function", "storage", "type", "property", "string", "number", "constant")


def base_section(palette: Palette) -> list[str]:
    """The base palette: colors, contrast and roles."""
    colors, roles = palette.base.colors, palette.base.roles
    out = [f"# {palette.name} Theme palette", "", palette.description, "",
           "Single source: the files in `palettes/`. Every port is generated from them, so the same roles use the same "
           "colors in every editor and terminal.", "",
           f"Contrast is measured against the `bg` background ({colors['bg']}), per WCAG (4.5:1 = AA for text).", ""]
    for title, items in GROUPS.items():
        out += [f"## {title}", "", "| Name | Hex | Contrast | Used for |", "|---|---|---|---|"]
        for name, use in items:
            value = contrast(colors[name], colors["bg"])
            out.append(f"| `{name}` | `{colors[name]}` | {value:.1f}:1 | {use} |")
        out.append("")

    out += ["## Syntax roles", "", "| Role | Color | Hex | Style | What it paints |", "|---|---|---|---|---|"]
    for role, (color, style) in roles["syntax"].items():
        out.append(f"| `{role}` | `{color}` | `{colors[color]}` | {style or '—'} | {ROLE_DESC.get(role, '')} |")
    out += ["", "## Diagnostics", "", "| Level | Color | Hex |", "|---|---|---|"]
    out += [f"| {k} | `{v}` | `{colors[v]}` |" for k, v in roles["diagnostic"].items()]
    out += ["", "## Git", "", "| State | Color | Hex |", "|---|---|---|"]
    out += [f"| {k} | `{v}` | `{colors[v]}` |" for k, v in roles["git"].items()]
    out += ["", "## UI rules", "",
            "- **One background**: editor, sidebar, tabs, status bar and terminal all use `bg`. "
            "Areas are separated by borders, not by blocks of color.",
            "- **Elevation by layers**: the higher an element floats, the lighter its background "
            "(`bg_1` → `bg_2` → `bg_3`).",
            "- **One accent**: `teal` is the only highlight color of the UI. Every other color is for syntax or state.",
            "- **Translucent backgrounds**: diff, search and diagnostic backgrounds are the state color mixed into "
            "`bg` (alpha in VS Code, `blend()` in Neovim).",
            "- **Bracket pairs**: `yellow` → `purple` → `cyan`, repeating (VS Code). In Neovim, rainbow-delimiters "
            "gets the same colors; set its highlight order to `RainbowDelimiterYellow`, `RainbowDelimiterViolet`, "
            "`RainbowDelimiterCyan` to match.",
            "- **Modes (Neovim)**: normal `teal`, insert `green`, visual `purple`, replace `red`, "
            "command `yellow`, terminal `cyan`.",
            ""]
    return out


def ratio(theme: Theme, role: str) -> str:
    """Contrast between a syntax role and the background."""
    return f"{contrast(theme.role(role), theme.color('bg')):.1f}:1"


def role_table(family: Family) -> list[str]:
    """Which color each syntax role uses, for families that change it."""
    roles_by_color: dict[str, list[str]] = {}
    for role, (color, _) in family.roles.get("syntax", {}).items():
        roles_by_color.setdefault(color, []).append(role)
    if not roles_by_color:
        return []
    return ["This family also changes which color each syntax role uses:", "", "| Color | Roles |", "|---|---|",
            *(f"| `{color}` | {', '.join(roles)} |" for color, roles in roles_by_color.items()), ""]


def family_section(family: Family, themes: list[Theme]) -> list[str]:
    """The same section for every family: text, roles and one row per theme."""
    columns = ["Theme", "Name", "`bg`", "`bg_4` (selection)", "Accent", *FAMILY_ROLES, "comment",
               "Contrast of keyword", "Contrast of comment"]
    out = [f"## {family.title}", "", family.description, "", *role_table(family),
           f"| {' | '.join(columns)} |", "|" + "---|" * len(columns)]
    for theme in themes:
        colors = [theme.color("bg"), theme.color("bg_4"), theme.accent,
                  *(theme.role(role) for role in (*FAMILY_ROLES, "comment"))]
        cells = [theme.label, *(f"`{value}`" for value in (theme.key, *colors)),
                 ratio(theme, "keyword"), ratio(theme, "comment")]
        out.append(f"| {' | '.join(cells)} |")
    return [*out, ""]


def render(palette: Palette, themes: list[Theme]) -> dict[str, str]:
    out = base_section(palette)
    for family in palette.families:
        members = [t for t in themes if t.family is family]
        if members:
            out += family_section(family, members)
    return {"docs/PALETTE.md": "\n".join(out)}
