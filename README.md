# Core Theme

One palette, every editor. Core Theme is a family of 44 dark themes generated from the files
in [`palettes/`](palettes), so code looks the same in VS Code, Neovim and your terminal.

The base theme has a charcoal background `#0A0A0A`, a sea-green accent `#80CBC4` and soft pastel syntax colors.

Download the files from the [releases page](https://github.com/DeuzivanViana/core-theme/releases):

| Editor or terminal | File | Install |
|---|---|---|
| VS Code | `core-theme-<version>.vsix` | [see below](#vs-code) |
| Neovim | `core-theme-neovim-<version>.zip` | [see below](#neovim) |
| kitty, Alacritty, Ghostty, WezTerm, Windows Terminal | `core-theme-<terminal>-<version>.zip` | [see below](#terminals) |
| Everything | `core-theme-all-<version>.zip` | |

Every file has the 44 themes. To get only one theme or one family, [build it yourself](#build-the-themes).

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

![Abyss family](docs/previews/abyss.svg)

The first twelve share the same syntax colors. Black only changes the backgrounds; the tinted variants also change the UI
accent and the comment color to match their hue. See [`docs/PALETTE.md`](docs/PALETTE.md) for the exact values.

![Core, Core Black and the tinted variants](docs/previews/core.svg)

## Installation

### VS Code

Install the `.vsix` with **Extensions: Install from VSIX...** in the command palette, or from a terminal:

```sh
code --install-extension core-theme-1.0.0.vsix
```

Then press `Ctrl+K Ctrl+T` (`Cmd+K Cmd+T` on macOS) and pick any **Core** theme.

### Neovim

`neovim/lua/core-theme/palette.lua` is a palette module for a colorscheme plugin to read; it is not a
colorscheme by itself:

- `M.colors` and `M.roles`: the base palette, and which color each element uses.
- `M.variants`: the colors each variant replaces in `M.colors`. Merge them over the whole palette, not only the
  background keys.
- `M.variant_meta`: variants that also change roles or turn italics off (the IR, Blood and Abyss families).

### Terminals

Unzip the file of your terminal and copy the theme you want, for example `kitty/core-theme-sakura.conf`.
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

## Build the themes

You need Python 3.10 or newer and nothing else. The files go to `target/`, with one folder per editor or terminal.

```sh
python3 -m core_theme list                              # theme, family and target names
python3 -m core_theme build                             # everything
python3 -m core_theme build --family blood               # one family
python3 -m core_theme build --theme sakura              # one theme
python3 -m core_theme build --theme sakura --target kitty,neovim
```

Every option takes one name or several separated by commas, and `--theme` and `--family` add up. `default` is the name
of the base theme. `target/` only keeps the last build of each editor or terminal; use `--out <folder>` to write
somewhere else.

`target/vscode` is a complete extension with the themes you chose. Copy it to `~/.vscode/extensions/core-theme` and
restart VS Code, or package it with `npx @vscode/vsce package`.

## Development

```
palettes/             the only place where colors live
  base.json           base colors and the color each element uses
  <family>.json       one file per family, with its themes
core_theme/           the generator (no dependencies)
  palette.py          reads palettes/ and resolves complete themes
  theme.py            the Theme and Family classes targets receive
  validation.py       checks on the palette files
  color.py            alpha and contrast helpers
  cli.py              the list, build, docs and check commands
  targets/            one module per output
docs/                 generated palette reference and previews, plus VS Code screenshots
scripts/package.sh    makes the release files in target/release/
target/               build output, not committed
tests/
```

`docs/PALETTE.md` and `docs/previews/` are generated; do not edit them by hand.

```sh
python3 -m core_theme docs                # regenerate docs/
python3 -m core_theme check               # fail if docs/ is out of date
python3 -m unittest                       # run the tests
ruff check                                # lint (pip install ruff)
```

**Release a version:** change `version` in `core_theme/targets/vscode/manifest.json`, describe it in `CHANGELOG.md` and
push to `main`. Then create a release on GitHub with a new tag for that version, such as `v1.0.0`. The release workflow
builds every theme and attaches the files.

**Add a theme:** add an entry to `themes` in the file of its family, with a `label` and the `colors` it changes;
everything else is inherited from `base.json`. Then run `docs` and list the theme in the two READMEs.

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
`core_theme/targets/__init__.py`. The paths start with the name it is registered under. Each theme arrives with every color and role already resolved.
