# Core Theme

One palette, every editor. Core Theme is a family of 44 dark themes generated from the files
in [`palettes/`](palettes), so code looks the same in VS Code, Neovim and your terminal.

The base theme has a charcoal background `#0A0A0A`, a sea-green accent `#80CBC4` and soft pastel syntax colors.

| Port | Files | Install |
|---|---|---|
| VS Code | [`ports/vscode`](ports/vscode) | [see below](#vs-code) |
| Neovim | [`ports/neovim`](ports/neovim) | [see below](#neovim) |
| kitty, Alacritty, Ghostty, WezTerm, Windows Terminal | [`ports/<terminal>`](ports) | [see below](#terminals) |

## Themes

| Theme | Background |
|---|---|
| **Core** | charcoal `#0A0A0A` |
| **Core Black** | pure black `#000000` |
| **Core Midnight** | deep navy, soft blue accent |
| **Core Ocean** | deep sea blue, aqua accent |
| **Core Forest** | green-black, sage accent |
| **Core Moss** | olive-black, lime accent |
| **Core Mocha** | warm coffee, amber accent |
| **Core Rose** | wine-black, rose accent |
| **Core Plum** | purple-black, lavender accent |
| **Core Dusk** | indigo, periwinkle accent |
| **Core Slate** | lighter blue-gray, steel accent (softer contrast) |
| **Core Graphite** | lighter neutral gray, sea-green accent (softer contrast) |

**Black palettes**: black or near-black backgrounds, each with its own syntax colors.

| Theme | Background | Mood |
|---|---|---|
| **Core Onyx** | pure black | muted, low-saturation pastels |
| **Core Aurora** | pure black | northern lights: aqua, mint, violet |
| **Core Glacier** | pure black | icy blues and frost |
| **Core Jade** | pure black | jade greens and gold |
| **Core Amethyst** | pure black | violets and orchid |
| **Core Sumi** | near black `#090908` | Japanese ink: indigo, vermilion, ochre |
| **Core Sakura** | near black `#0A0809` | cherry blossom pinks and leaf green |
| **Core Ember** | near black `#0A0908` | warm embers: copper, amber |
| **Core Velvet** | near black `#0B0708` | wine and gold |
| **Core Coral** | near black `#080A0A` | tropical teal and coral |

![Black palettes](docs/previews/black-palettes.svg)

**IR family**: pure black, cream text, gray comments, **no italics**. Every variant has the same balance; only the
hues change.

| Theme | Keywords | Strings |
|---|---|---|
| **Core IR Seafoam** | lavender | aqua |
| **Core IR Dune** | cyan | gold |
| **Core IR Lagoon** | lilac | cyan |
| **Core IR Peach** | mint | peach |
| **Core IR Blossom** | pink | sky blue |
| **Core IR Olive** | olive | pink |
| **Core IR Salmon** | salmon | periwinkle |
| **Core IR Sand** | sand | orchid |
| **Core IR Amber** | amber | lilac |
| **Core IR Frost** | sky blue | lime |

![IR family](docs/previews/ir.svg)

**Blood family**: blood red over black, bone and parchment neutrals, **no italics**.

| Theme | Background | Mood |
|---|---|---|
| **Core Blood** | charcoal `#0A0A0A` | blood red, bone and parchment |
| **Core Blood Black** | pure black | the same, on pure black |
| **Core Blood Arterial** | pure black | brighter red, pinks and gold |
| **Core Blood Clot** | wine black `#0D0809` | dried, softer reds and earth tones |
| **Core Blood Bone** | pure black | almost monochrome: only the red stands out |
| **Core Blood Moon** | pure black | red against cold steel blue |

![Blood family](docs/previews/blood.svg)

**Abyss family**: ocean blue over black, pearl text, readable comments, **no italics**.

| Theme | Background | Mood |
|---|---|---|
| **Core Abyss** | charcoal `#0A0A0A` | ocean blue, seafoam and amber |
| **Core Abyss Black** | pure black | the same, on pure black |
| **Core Abyss Reef** | pure black | vivid: bright cyan, mint and coral |
| **Core Abyss Drift** | blue-black `#080D10` | softer, muted blues for long sessions |
| **Core Abyss Pearl** | pure black | almost monochrome: only the blue stands out |
| **Core Abyss Lantern** | pure black | deep blue lit by warm amber |

| Core Abyss | Core Abyss Black |
|---|---|
| ![Core Abyss](docs/screenshots/abyss.png) | ![Core Abyss Black](docs/screenshots/abyss-black.png) |

| Core Abyss Reef | Core Abyss Drift |
|---|---|
| ![Core Abyss Reef](docs/screenshots/abyss-reef.png) | ![Core Abyss Drift](docs/screenshots/abyss-drift.png) |

| Core Abyss Pearl | Core Abyss Lantern |
|---|---|
| ![Core Abyss Pearl](docs/screenshots/abyss-pearl.png) | ![Core Abyss Lantern](docs/screenshots/abyss-lantern.png) |

![Abyss family](docs/previews/abyss.svg)

The first twelve share the same syntax colors. Black only changes the backgrounds; the tinted variants also change the UI
accent and the comment color to match their hue. See [`docs/PALETTE.md`](docs/PALETTE.md) for the exact values.

![Core, Core Black and the tinted variants](docs/previews/core.svg)

## Installation

### VS Code

Package the extension and install it:

```sh
cd ports/vscode
npx @vscode/vsce package
code --install-extension core-theme-2.2.0.vsix
```

Or copy `ports/vscode` to `~/.vscode/extensions/core-theme` and restart VS Code.

Then press `Ctrl+K Ctrl+T` (`Cmd+K Cmd+T` on macOS) and pick any **Core** theme.

### Neovim

`ports/neovim/lua/core-theme/palette.lua` is a palette module for a colorscheme plugin to read; it is not a
colorscheme by itself:

- `M.colors` and `M.roles`: the base palette, and which color each element uses.
- `M.variants`: the colors each variant replaces in `M.colors`. Merge them over the whole palette, not only the
  background keys.
- `M.variant_meta`: variants that also change roles or turn italics off (the IR, Blood and Abyss families).

### Terminals

Copy the file of the theme you want from `ports/<terminal>/`, for example `ports/kitty/core-theme-sakura.conf`.
The first lines of each file say where it goes and how to include it. For Windows Terminal, paste the JSON object
into the `schemes` array of `settings.json` and set `colorScheme` in a profile.

## Colors look different than expected?

Something else is probably overriding the theme colors:

1. Open `Ctrl+Shift+P` → **Preferences: Open User Settings (JSON)**.
2. Look for `workbench.colorCustomizations` and `editor.tokenColorCustomizations`.
   Some theme extensions write the accent, borders and line highlight into these blocks, and unscoped entries
   apply to *every* theme. Delete those blocks, or move their content inside `"[Theme Name]": { ... }`.
3. Also look for settings left by other theme extensions, and disable or uninstall the ones you no longer use.
4. Make sure `editor.semanticHighlighting.enabled` is not `false`.

## Recommended settings

```jsonc
{
  "workbench.colorTheme": "Core",
  "editor.semanticHighlighting.enabled": true,
  "editor.bracketPairColorization.enabled": true,
  "editor.guides.bracketPairs": "active",
  "editor.cursorBlinking": "smooth",
  "window.titleBarStyle": "custom"
}
```

## Development

```
palettes/             the only place where colors live
  base.json           base colors and the color each element uses
  <family>.json       one file per family, with its themes
core_theme/           the generator (Python 3.10+, no dependencies)
  palette.py          reads palettes/ and resolves complete themes
  theme.py            the Theme and Family classes targets receive
  validation.py       checks on the palette files
  color.py            alpha and contrast helpers
  cli.py              the list, build and check commands
  targets/            one module per output
ports/                generated files, ready to use
docs/                 generated palette reference and previews, plus VS Code screenshots
tests/
```

Everything under `ports/*/` comes from the generator, except the README, changelog, license and icon of the VS Code
extension. Do not edit generated files by hand.

```sh
python3 -m core_theme list                # theme and target names
python3 -m core_theme build               # regenerate everything
python3 -m core_theme check               # fail if a generated file is out of date or left over
python3 -m unittest                       # run the tests
ruff check                                # lint (pip install ruff)
```

To export only some themes or targets to another folder:

```sh
python3 -m core_theme build --out ~/themes --target neovim,kitty --theme sakura,onyx
```

`default` is the name of the base theme.

**Add a theme:** add an entry to `themes` in the file of its family, with a `label` and the `colors` it changes;
everything else is inherited from `base.json`. Then run `build` and list the theme in the two READMEs.

**Add a family:** create `palettes/<family>.json`. The generator finds it by itself, including for the palette
reference and the preview images.

```jsonc
{
  "order": 7,                       // position in the theme list
  "title": "Night family",          // section in docs/PALETTE.md
  "description": "What makes it different.",
  "preview": "core",                // optional: share a preview image; default is one per family
  "plain": true,                    // optional: no italics in code
  "brackets": ["red", "blue", "night_glow"],                   // optional: bracket pair colors
  "roles": { "syntax": { "keyword": ["night_glow", ""] } },    // optional: only the roles that change
  "themes": {
    "night": { "label": "Night", "colors": { "bg": "#05060A", "night_glow": "#9AB8FF" } }
  }
}
```

A family can define new colors, like `night_glow`, as long as each of its themes has them. Mistakes such as a
misspelled name or an invalid hex stop the build with a message that says where they are.

**Add an editor or terminal:** create a module in `core_theme/targets/` with a function
`render(palette, themes)` that returns `{relative path: file content}`, and register it in
`core_theme/targets/__init__.py`. Each theme arrives with every color and role already resolved.
