"""docs/previews/*.svg: contact sheets with a small editor mockup per theme."""
from html import escape

from ..palette import Palette
from ..theme import Theme

BASE_SHEET = "core"   # the sheet that starts with the base theme

COLUMNS = 3
CARD_W, CARD_H, GAP = 560, 330, 16
SIDEBAR_W, TAB_H, STATUS_H = 120, 30, 24
LINE_H, CHAR_W, FONT_SIZE = 19, 7.23, 12

FILES = ("src", "palette.ts", "theme.json", "README.md")

# One list per line of code; each token is (text, syntax role).
CODE = [
    [("// One palette, every editor", "comment")],
    [("import", "control"), (" { ", "punctuation"), ("readFile", "variable"), (" } ", "punctuation"),
     ("from", "control"), (" 'node:fs'", "string")],
    [],
    [("export", "control"), (" class ", "storage"), ("Palette", "type"), ("<", "punctuation"), ("T", "type_param"),
     ("> {", "punctuation")],
    [("  private ", "storage"), ("colors", "property"), (" = ", "operator"), ("new ", "keyword"), ("Map", "type"),
     ("()", "punctuation")],
    [("  @cached", "decorator")],
    [("  load", "function"), ("(", "punctuation"), ("path", "parameter"), (": ", "punctuation"), ("string", "type"),
     (", ", "punctuation"), ("dark", "parameter"), (" = ", "operator"), ("true", "boolean"), (") {", "punctuation")],
    [("    if", "control"), (" (", "punctuation"), ("!", "operator"), ("path", "variable"), (") ", "punctuation"),
     ("return", "control"), (" null", "constant")],
    [("    const ", "storage"), ("data", "variable"), (" = ", "operator"), ("JSON", "module"), (".", "punctuation"),
     ("parse", "function"), ("(", "punctuation"), ("readFile", "function"), ("(", "punctuation"),
     ("path", "variable"), ("))", "punctuation")],
    [("    this", "self"), (".", "punctuation"), ("colors", "property"), (".", "punctuation"), ("set", "function"),
     ("(", "punctuation"), ("'bg'", "string"), (", ", "punctuation"), ("0x0A", "number"), (")", "punctuation")],
    [("    return", "control"), (" /^#[0-9a-f]{6}$/i", "regex"), (".", "punctuation"), ("test", "function"),
     ("(", "punctuation"), ("data", "variable"), (".", "punctuation"), ("bg", "property"), (")", "punctuation")],
    [("  }", "punctuation")],
    [("}", "punctuation")],
]
CURRENT_LINE = 8


def text(x: float, y: float, content: str, color: str, style: str = "") -> str:
    return f'<text x="{x:g}" y="{y:g}" fill="{color}"{style}>{escape(content)}</text>'


def rect(x: float, y: float, w: float, h: float, color: str) -> str:
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{color}"/>'


def code_line(theme: Theme, tokens: list[tuple[str, str]], x: float, y: float) -> str:
    spans = []
    for content, role in tokens:
        style = theme.syntax[role][1]
        italic = ' font-style="italic"' if "italic" in style else ""
        spans.append(f'<tspan fill="{theme.role(role)}"{italic}>{escape(content)}</tspan>')
    return f'<text x="{x:g}" y="{y:g}" xml:space="preserve">{"".join(spans)}</text>'


def card(theme: Theme, x: float, y: float) -> str:
    """One editor mockup, drawn at (x, y)."""
    c = theme.color
    out = [f'<g transform="translate({x} {y})">', rect(0, 0, CARD_W, CARD_H, c("bg"))]

    out += [rect(SIDEBAR_W, 0, 1, CARD_H - STATUS_H, c("border")), text(14, 20, "EXPLORER", c("fg_1"))]
    for i, name in enumerate(FILES):
        active = name == "palette.ts"
        if active:
            out.append(rect(0, 28 + i * 21, SIDEBAR_W, 21, c("bg_2")))
        out.append(text(14, 43 + i * 21, name, theme.accent if active else c("fg_2")))

    out += [rect(SIDEBAR_W + 1, TAB_H, CARD_W - SIDEBAR_W - 1, 1, c("border")),
            rect(SIDEBAR_W + 1, 0, 98, 2, theme.accent),
            text(SIDEBAR_W + 14, 20, "palette.ts", c("fg")), text(SIDEBAR_W + 116, 20, "theme.json", c("fg_3"))]

    code_x, top = SIDEBAR_W + 48, TAB_H + 10
    out.append(rect(SIDEBAR_W + 1, top + (CURRENT_LINE - 1) * LINE_H, CARD_W - SIDEBAR_W - 1, LINE_H, c("bg_1")))
    for number, tokens in enumerate(CODE, 1):
        baseline = top + number * LINE_H - 5
        color = c("fg_2") if number == CURRENT_LINE else c("line_nr")
        out.append(text(SIDEBAR_W + 34, baseline, str(number), color, ' text-anchor="end"'))
        out.append(code_line(theme, tokens, code_x, baseline))
    cursor_x = code_x + CHAR_W * sum(len(content) for content, _ in CODE[CURRENT_LINE - 1])
    out.append(rect(cursor_x + 1, top + (CURRENT_LINE - 1) * LINE_H + 2, 2, LINE_H - 4, c("gold")))

    out += [rect(0, CARD_H - STATUS_H, CARD_W, 1, c("border")),
            text(14, CARD_H - 8, theme.label, theme.accent, ' font-weight="bold"'),
            text(CARD_W - 14, CARD_H - 8, "main", c("fg_2"), ' text-anchor="end"'),
            f'<rect x="0.5" y="0.5" width="{CARD_W - 1}" height="{CARD_H - 1}" fill="none" stroke="{c("bg_4")}"/>',
            "</g>"]
    return "\n".join(out)


def sheet(themes: list[Theme]) -> str:
    columns = min(COLUMNS, len(themes))
    rows = -(-len(themes) // columns)
    width, height = columns * (CARD_W + GAP) + GAP, rows * (CARD_H + GAP) + GAP
    cards = [card(t, GAP + i % columns * (CARD_W + GAP), GAP + i // columns * (CARD_H + GAP))
             for i, t in enumerate(themes)]
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'font-family="\'DejaVu Sans Mono\', Menlo, Consolas, monospace" font-size="{FONT_SIZE}">',
        rect(0, 0, width, height, "#030303"), *cards, "</svg>", ""])


def render(palette: Palette, themes: list[Theme]) -> dict[str, str]:
    """One sheet per family; families with the same `preview` name share a sheet."""
    sheets: dict[str, list[Theme]] = {}
    for theme in themes:
        sheets.setdefault(theme.family.preview if theme.family else BASE_SHEET, []).append(theme)
    return {f"docs/previews/{name}.svg": sheet(members) for name, members in sheets.items()}
