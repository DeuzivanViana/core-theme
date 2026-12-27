# Core Theme palette

A dark theme with a charcoal background, a sea-green accent and soft pastel syntax colors.

Single source: the files in `palettes/`. Every port is generated from them, so the same roles use the same colors in every editor and terminal.

Contrast is measured against the `bg` background (#0A0A0A), per WCAG (4.5:1 = AA for text).

## Backgrounds (layers, darkest to lightest)

| Name | Hex | Contrast | Used for |
|---|---|---|---|
| `bg_dim` | `#060606` | 1.0:1 | Shadows; inactive windows with `dim_inactive` (Neovim) |
| `bg` | `#0A0A0A` | 1.0:1 | Main background: editor, sidebar, tabs, status bar, terminal |
| `bg_1` | `#111213` | 1.1:1 | Surface: cursor line, inputs, hovers, floating windows, VS Code suggest widget |
| `bg_2` | `#17181A` | 1.1:1 | Raised: Neovim completion menu, focused list item, widget titles |
| `bg_3` | `#1E2023` | 1.2:1 | Hover/selection inside menus, secondary buttons |
| `bg_4` | `#2A2D31` | 1.4:1 | Text selection, float borders, active indent guides, Neovim window separators |
| `border` | `#1C1E21` | 1.2:1 | Dividers between VS Code panels |
| `line_nr` | `#3A3D42` | 1.8:1 | Line numbers |

## Text

| Name | Hex | Contrast | Used for |
|---|---|---|---|
| `fg` | `#D9D9D9` | 14.0:1 | Main text, variables |
| `fg_1` | `#B4B5B8` | 9.7:1 | Secondary text: menus, general UI |
| `fg_2` | `#85868C` | 5.5:1 | Muted text: sidebar, current line number, blockquotes |
| `fg_3` | `#5C5D63` | 3.0:1 | Subtle text: comments, inactive tabs, inlay hints |

## Accents

| Name | Hex | Contrast | Used for |
|---|---|---|---|
| `teal` | `#80CBC4` | 10.6:1 | UI accent (active tab, badges, buttons, matches, normal mode); hints |
| `cyan` | `#6EBAD7` | 9.1:1 | Keywords, control flow, operators, punctuation, headings |
| `blue` | `#6A90D0` | 6.1:1 | Functions and methods; info; git modified |
| `purple` | `#A178C4` | 5.7:1 | Declarations (const, let, fn, class), attributes, decorators |
| `pink` | `#D6808F` | 6.9:1 | Booleans, language constants (null, nil, None), regex, escapes |
| `red` | `#C85E60` | 4.9:1 | Properties, keys (JSON/YAML), HTML tags, modules; error; git deleted |
| `orange` | `#CD775C` | 6.0:1 | Numbers, type parameters, CSS ids; git conflict |
| `yellow` | `#D5B05F` | 9.6:1 | Types, classes, interfaces, components; warning; search |
| `green` | `#A3C679` | 10.3:1 | Strings; git added; success |
| `steel` | `#90A9BC` | 8.1:1 | self/this, enum members, readonly properties, CSS properties |
| `gold` | `#FFCC00` | 13.1:1 | Cursor |

## Bright variants (terminal ANSI 8-15)

| Name | Hex | Contrast | Used for |
|---|---|---|---|
| `bright_red` | `#D97A7C` | 6.6:1 | ANSI 9 |
| `bright_green` | `#B8D696` | 12.3:1 | ANSI 10 |
| `bright_yellow` | `#E2C47F` | 11.7:1 | ANSI 11 |
| `bright_blue` | `#89A9DE` | 8.3:1 | ANSI 12 |
| `bright_purple` | `#B795D4` | 7.8:1 | ANSI 13 |
| `bright_cyan` | `#8CCBE3` | 11.1:1 | ANSI 14 |
| `white` | `#FFFFFF` | 19.8:1 | ANSI 15 |

## Syntax roles

| Role | Color | Hex | Style | What it paints |
|---|---|---|---|---|
| `comment` | `fg_3` | `#5C5D63` | italic | Comments |
| `keyword` | `cyan` | `#6EBAD7` | — | Keywords (`new`, `in`, `typeof`) |
| `control` | `cyan` | `#6EBAD7` | italic | Control flow (`if`, `for`, `return`, `import`) |
| `storage` | `purple` | `#A178C4` | — | Declarations (`const`, `let`, `function`, `class`, `def`, `fn`) |
| `operator` | `cyan` | `#6EBAD7` | — | Operators |
| `punctuation` | `cyan` | `#6EBAD7` | — | Punctuation and delimiters |
| `function` | `blue` | `#6A90D0` | — | Functions and methods (definition and call) |
| `type` | `yellow` | `#D5B05F` | — | Types, classes, interfaces, structs |
| `property` | `red` | `#C85E60` | — | Properties / fields |
| `key` | `red` | `#C85E60` | — | Object keys, JSON, YAML, TOML |
| `tag` | `red` | `#C85E60` | — | HTML/XML tags |
| `module` | `red` | `#C85E60` | italic | Namespaces, modules, packages |
| `attribute` | `purple` | `#A178C4` | — | HTML attributes |
| `decorator` | `purple` | `#A178C4` | italic | Decorators, annotations, macros |
| `string` | `green` | `#A3C679` | — | Strings |
| `number` | `orange` | `#CD775C` | — | Numbers |
| `type_param` | `orange` | `#CD775C` | — | Type parameters / generics |
| `boolean` | `pink` | `#D6808F` | — | `true` / `false` |
| `constant` | `pink` | `#D6808F` | — | Language constants (`null`, `nil`, `None`) |
| `regex` | `pink` | `#D6808F` | — | Regular expressions |
| `escape` | `pink` | `#D6808F` | — | Escapes (`\n`, `&amp;`) |
| `self` | `steel` | `#90A9BC` | italic | `self` / `this` |
| `enum_member` | `steel` | `#90A9BC` | — | Enum members, constants |
| `readonly` | `steel` | `#90A9BC` | — | Readonly properties |
| `variable` | `fg` | `#D9D9D9` | — | Variables |
| `parameter` | `fg` | `#D9D9D9` | italic | Parameters |
| `heading` | `cyan` | `#6EBAD7` | bold | Headings (Markdown) |
| `link` | `red` | `#C85E60` | underline | Links |

## Diagnostics

| Level | Color | Hex |
|---|---|---|
| error | `red` | `#C85E60` |
| warn | `yellow` | `#D5B05F` |
| info | `blue` | `#6A90D0` |
| hint | `teal` | `#80CBC4` |
| ok | `green` | `#A3C679` |

## Git

| State | Color | Hex |
|---|---|---|
| added | `green` | `#A3C679` |
| modified | `blue` | `#6A90D0` |
| deleted | `red` | `#C85E60` |
| untracked | `green` | `#A3C679` |
| ignored | `fg_3` | `#5C5D63` |
| conflict | `orange` | `#CD775C` |
| renamed | `teal` | `#80CBC4` |

## UI rules

- **One background**: editor, sidebar, tabs, status bar and terminal all use `bg`. Areas are separated by borders, not by blocks of color.
- **Elevation by layers**: the higher an element floats, the lighter its background (`bg_1` → `bg_2` → `bg_3`).
- **One accent**: `teal` is the only highlight color of the UI. Every other color is for syntax or state.
- **Translucent backgrounds**: diff, search and diagnostic backgrounds are the state color mixed into `bg` (alpha in VS Code, `blend()` in Neovim).
- **Bracket pairs**: `yellow` → `purple` → `cyan`, repeating (VS Code). In Neovim, rainbow-delimiters gets the same colors; set its highlight order to `RainbowDelimiterYellow`, `RainbowDelimiterViolet`, `RainbowDelimiterCyan` to match.
- **Modes (Neovim)**: normal `teal`, insert `green`, visual `purple`, replace `red`, command `yellow`, terminal `cyan`.

## Black variant

Same palette and roles as the base theme; only the background layers move one step down, so the background is pure black. The distance between layers is kept, so the selection, the cursor line and floating windows remain distinguishable.

Here `bg_dim` is *lighter* than the background: in Neovim, with `dim_inactive = true`, unfocused windows turn charcoal (`#0A0A0A`) while the focused one stays black.

| Theme | Name | `bg` | `bg_4` (selection) | Accent | keyword | control | function | storage | type | property | string | number | constant | comment | Contrast of keyword | Contrast of comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core Black | `black` | `#000000` | `#26292D` | `#80CBC4` | `#6EBAD7` | `#6EBAD7` | `#6A90D0` | `#A178C4` | `#D5B05F` | `#C85E60` | `#A3C679` | `#CD775C` | `#D6808F` | `#5C5D63` | 9.7:1 | 3.2:1 |

## Tinted variants

Each one tints the background layers with a single hue and swaps the UI accent (`teal`, plus `bright_cyan` for hovers) for a color that matches it. `fg_3` (comments) is tinted too and kept at 3.2:1 or more against `bg`. Syntax colors and roles are the same as the base theme.

| Theme | Name | `bg` | `bg_4` (selection) | Accent | keyword | control | function | storage | type | property | string | number | constant | comment | Contrast of keyword | Contrast of comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core Midnight | `midnight` | `#090C11` | `#212B40` | `#7FB4CA` | `#6EBAD7` | `#6EBAD7` | `#6A90D0` | `#A178C4` | `#D5B05F` | `#C85E60` | `#A3C679` | `#CD775C` | `#D6808F` | `#5C6475` | 9.0:1 | 3.3:1 |
| Core Ocean | `ocean` | `#070E11` | `#1C3942` | `#6FC2C6` | `#6EBAD7` | `#6EBAD7` | `#6A90D0` | `#A178C4` | `#D5B05F` | `#C85E60` | `#A3C679` | `#CD775C` | `#D6808F` | `#55676D` | 9.0:1 | 3.3:1 |
| Core Forest | `forest` | `#090F0C` | `#253A2F` | `#8FC2A2` | `#6EBAD7` | `#6EBAD7` | `#6A90D0` | `#A178C4` | `#D5B05F` | `#C85E60` | `#A3C679` | `#CD775C` | `#D6808F` | `#536A5E` | 8.9:1 | 3.3:1 |
| Core Moss | `moss` | `#0E0F0A` | `#343927` | `#B5C27A` | `#6EBAD7` | `#6EBAD7` | `#6A90D0` | `#A178C4` | `#D5B05F` | `#C85E60` | `#A3C679` | `#CD775C` | `#D6808F` | `#646A53` | 8.9:1 | 3.4:1 |
| Core Mocha | `mocha` | `#100D0A` | `#3A3027` | `#D8A657` | `#6EBAD7` | `#6EBAD7` | `#6A90D0` | `#A178C4` | `#D5B05F` | `#C85E60` | `#A3C679` | `#CD775C` | `#D6808F` | `#6F6358` | 8.9:1 | 3.3:1 |
| Core Rose | `rose` | `#0F0A0B` | `#3A262B` | `#D6909F` | `#6EBAD7` | `#6EBAD7` | `#6A90D0` | `#A178C4` | `#D5B05F` | `#C85E60` | `#A3C679` | `#CD775C` | `#D6808F` | `#755C62` | 9.0:1 | 3.2:1 |
| Core Plum | `plum` | `#0D0A0F` | `#33253A` | `#B49CD6` | `#6EBAD7` | `#6EBAD7` | `#6A90D0` | `#A178C4` | `#D5B05F` | `#C85E60` | `#A3C679` | `#CD775C` | `#D6808F` | `#6D5C75` | 9.1:1 | 3.2:1 |
| Core Dusk | `dusk` | `#0A0A12` | `#24243F` | `#9AA5E6` | `#6EBAD7` | `#6EBAD7` | `#6A90D0` | `#A178C4` | `#D5B05F` | `#C85E60` | `#A3C679` | `#CD775C` | `#D6808F` | `#60607B` | 9.1:1 | 3.2:1 |
| Core Slate | `slate` | `#14161A` | `#323942` | `#8EB3CF` | `#6EBAD7` | `#6EBAD7` | `#6A90D0` | `#A178C4` | `#D5B05F` | `#C85E60` | `#A3C679` | `#CD775C` | `#D6808F` | `#606B7B` | 8.3:1 | 3.4:1 |
| Core Graphite | `graphite` | `#191919` | `#3D3D3D` | `#80CBC4` | `#6EBAD7` | `#6EBAD7` | `#6A90D0` | `#A178C4` | `#D5B05F` | `#C85E60` | `#A3C679` | `#CD775C` | `#D6808F` | `#6E6E6E` | 8.1:1 | 3.4:1 |

## Black palettes

Pure black (`#000000`) or near-black backgrounds, each with its own syntax palette. The roles stay the same as the base theme (keywords use `cyan`, functions `blue`, types `yellow`, strings `green`, and so on); only the color behind each name changes. Every syntax color has 6:1 or more against `bg`, and comments 3.3:1 or more.

| Theme | Name | `bg` | `bg_4` (selection) | Accent | keyword | control | function | storage | type | property | string | number | constant | comment | Contrast of keyword | Contrast of comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core Onyx | `onyx` | `#000000` | `#282828` | `#A9B7C6` | `#8C9BB4` | `#8C9BB4` | `#D8CCB0` | `#A797C2` | `#CDBD8C` | `#C9A3A3` | `#9DB898` | `#D3A07E` | `#C49AB4` | `#616161` | 7.5:1 | 3.4:1 |
| Core Aurora | `aurora` | `#000000` | `#182D37` | `#7FD8C6` | `#78C8D8` | `#78C8D8` | `#8AB4F8` | `#B79CF2` | `#E9D48C` | `#F0A3C0` | `#97E0A8` | `#F5B48A` | `#E79CE0` | `#53626A` | 11.1:1 | 3.3:1 |
| Core Glacier | `glacier` | `#000000` | `#162539` | `#8CC8F0` | `#7DB4E6` | `#7DB4E6` | `#A9D6F2` | `#9AA6F0` | `#9FE3DC` | `#B5C6E0` | `#C2E2B2` | `#E9C28E` | `#D2AEEA` | `#58616F` | 9.5:1 | 3.4:1 |
| Core Jade | `jade` | `#000000` | `#1A352A` | `#6CCBA2` | `#6CC4A0` | `#6CC4A0` | `#8DD3C4` | `#9DB8E8` | `#E6D08E` | `#D9BA78` | `#ADD67C` | `#E3A274` | `#D2A2DA` | `#51675E` | 10.0:1 | 3.5:1 |
| Core Amethyst | `amethyst` | `#000000` | `#2A1A35` | `#B894F4` | `#B18CF0` | `#B18CF0` | `#8DB2F6` | `#D78DE2` | `#F0D192` | `#F0A9C8` | `#A9E0B4` | `#F5B183` | `#F28DB4` | `#6B5C75` | 7.9:1 | 3.4:1 |
| Core Sumi | `sumi` | `#090908` | `#2E2C29` | `#D9805F` | `#7D90C8` | `#7D90C8` | `#E2D3B4` | `#A887B8` | `#D7B46B` | `#D98463` | `#9DB78A` | `#E39C6B` | `#C97D8E` | `#69635D` | 6.4:1 | 3.4:1 |
| Core Sakura | `sakura` | `#0A0809` | `#31272A` | `#E8A0B8` | `#E6A0B8` | `#E6A0B8` | `#9EC4E8` | `#C7A4E2` | `#E9D0A2` | `#F0B4A2` | `#A9D2A2` | `#F2A28E` | `#DE8FB0` | `#755C64` | 9.6:1 | 3.3:1 |
| Core Ember | `ember` | `#0A0908` | `#322A26` | `#F0A35E` | `#E8875E` | `#E8875E` | `#F0C47C` | `#D9806A` | `#F2D58C` | `#E4AB8C` | `#BCC67C` | `#F59D6E` | `#E57A7E` | `#72625A` | 7.6:1 | 3.4:1 |
| Core Velvet | `velvet` | `#0B0708` | `#342427` | `#E0B470` | `#D98C9C` | `#D98C9C` | `#E8C992` | `#BC86B4` | `#EFD7A2` | `#E2A292` | `#B9CA92` | `#F0A17A` | `#E37E90` | `#785E63` | 7.8:1 | 3.4:1 |
| Core Coral | `coral` | `#080A0A` | `#263032` | `#FF9E80` | `#5EC8C0` | `#5EC8C0` | `#80B9F0` | `#F08C8C` | `#F0D07C` | `#F2AA92` | `#A2D892` | `#FFA080` | `#F49AC2` | `#55696D` | 9.9:1 | 3.4:1 |

## IR family

Pure black background, cream text (`#F6F3E8`), gray comments and **no italics anywhere**. Each variant keeps the same lightness and saturation for every role and rotates the hues (in OKLCH), so the balance stays the same and only the colors change. Strings are kept vivid. Terminal and state colors (errors, git) are the same in all of them.

This family also changes which color each syntax role uses:

| Color | Roles |
|---|---|
| `fg_3` | comment |
| `ir_keyword` | keyword, storage, tag, heading, link |
| `ir_statement` | control |
| `fg` | operator, variable, parameter |
| `fg_1` | punctuation |
| `ir_func` | function |
| `ir_type` | type, module, type_param |
| `ir_ident` | property, key, attribute, self, readonly |
| `ir_special` | decorator, regex |
| `ir_string` | string |
| `ir_number` | number |
| `ir_const` | boolean, constant, enum_member |
| `ir_delim` | escape |

| Theme | Name | `bg` | `bg_4` (selection) | Accent | keyword | control | function | storage | type | property | string | number | constant | comment | Contrast of keyword | Contrast of comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core IR Seafoam | `ir-seafoam` | `#000000` | `#3A2649` | `#BDBFFA` | `#BDBFFA` | `#8E8EC7` | `#E5DDA9` | `#BDBFFA` | `#EFFFED` | `#E1BDE9` | `#00FFC2` | `#FF8AAB` | `#81CEBE` | `#7C7C7C` | 12.0:1 | 5.0:1 |
| Core IR Dune | `ir-dune` | `#000000` | `#00364A` | `#82D5DD` | `#82D5DD` | `#4CA4AD` | `#FFCECC` | `#82D5DD` | `#FEF8F4` | `#A2D3F6` | `#FEC200` | `#AAAAFF` | `#C8BE82` | `#7C7C7C` | 12.5:1 | 5.0:1 |
| Core IR Lagoon | `ir-lagoon` | `#000000` | `#472238` | `#DBB6E6` | `#DBB6E6` | `#AA85B4` | `#C9E6BB` | `#DBB6E6` | `#EBFFF9` | `#F1BACE` | `#00EAFE` | `#FF9371` | `#82C9DB` | `#7C7C7C` | 11.8:1 | 5.0:1 |
| Core IR Peach | `ir-peach` | `#000000` | `#003A34` | `#98D6B1` | `#98D6B1` | `#64A582` | `#F9CBED` | `#98D6B1` | `#FEF8F8` | `#93DBDA` | `#FF986D` | `#56C0FF` | `#E6AF8B` | `#7C7C7C` | 12.6:1 | 5.0:1 |
| Core IR Blossom | `ir-blossom` | `#000000` | `#4C2123` | `#EEB1CA` | `#EEB1CA` | `#BC8097` | `#B1EAD5` | `#EEB1CA` | `#F1FCFE` | `#F5BCB2` | `#5FC2FF` | `#FD9B00` | `#97C1EC` | `#7C7C7C` | 11.8:1 | 5.0:1 |
| Core IR Olive | `ir-olive` | `#000000` | `#1E3816` | `#C5CB91` | `#C5CB91` | `#939A60` | `#DAD6FF` | `#C5CB91` | `#FFF7FD` | `#ADD9B5` | `#FE8EB6` | `#00D8D7` | `#E8A9B2` | `#7C7C7C` | 12.3:1 | 5.0:1 |
| Core IR Salmon | `ir-salmon` | `#000000` | `#49260C` | `#F4B3AA` | `#F4B3AA` | `#C18278` | `#A9E8F0` | `#F4B3AA` | `#F5FAFF` | `#EBC39E` | `#A0B2FE` | `#C2BB00` | `#B6B6EC` | `#7C7C7C` | 11.9:1 | 5.0:1 |
| Core IR Sand | `ir-sand` | `#000000` | `#303404` | `#DAC38B` | `#DAC38B` | `#A8925A` | `#CCDCFE` | `#DAC38B` | `#FBF8FF` | `#C1D4A4` | `#FE8CEB` | `#00DA9C` | `#E1A9C8` | `#7C7C7C` | 12.2:1 | 5.0:1 |
| Core IR Amber | `ir-amber` | `#000000` | `#3B2F00` | `#E7BC8F` | `#E7BC8F` | `#B58C5D` | `#BFE0FE` | `#E7BC8F` | `#F9F9FF` | `#D1CF9C` | `#DB96FE` | `#3FD566` | `#D6ACD8` | `#7C7C7C` | 12.0:1 | 5.0:1 |
| Core IR Frost | `ir-frost` | `#000000` | `#163150` | `#97CFE8` | `#97CFE8` | `#659DB7` | `#FDD1BD` | `#97CFE8` | `#FFF9EB` | `#B9CCF4` | `#E3ED68` | `#CF98FE` | `#B3C496` | `#7C7C7C` | 12.4:1 | 5.0:1 |

## Blood family

Blood red (`#DC1F3A`) over black, with bone and parchment neutrals and **no italics**. Blood and Blood Black share the same syntax colors; the others move the balance.

The base red measures about 4:1 on these backgrounds, a little under AA for text. It is kept exact in Blood, Blood Black and Blood Bone; the other three use a brighter or softer red above 4.5:1. Errors use a different red from keywords, and hints are steel instead of the accent.

This family also changes which color each syntax role uses:

| Color | Roles |
|---|---|
| `fg_3` | comment |
| `blood_keyword` | keyword, control, storage, tag, heading |
| `blood_punct` | operator, punctuation |
| `blood_func` | function |
| `blood_type` | type, module, attribute, type_param |
| `blood_prop` | property, key, readonly |
| `blood_special` | decorator, regex, escape |
| `blood_string` | string |
| `blood_number` | number, enum_member |
| `blood_const` | boolean, constant, self, link |
| `fg` | variable, parameter |

| Theme | Name | `bg` | `bg_4` (selection) | Accent | keyword | control | function | storage | type | property | string | number | constant | comment | Contrast of keyword | Contrast of comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core Blood | `blood` | `#0A0A0A` | `#3A171F` | `#DC1F3A` | `#DC1F3A` | `#DC1F3A` | `#FFFFFF` | `#DC1F3A` | `#A8A195` | `#C8C5BE` | `#D1BC8C` | `#D1BC8C` | `#FF4258` | `#686868` | 4.1:1 | 3.6:1 |
| Core Blood Black | `blood-black` | `#000000` | `#34141B` | `#DC1F3A` | `#DC1F3A` | `#DC1F3A` | `#FFFFFF` | `#DC1F3A` | `#A8A195` | `#C8C5BE` | `#D1BC8C` | `#D1BC8C` | `#FF4258` | `#686868` | 4.3:1 | 3.8:1 |
| Core Blood Arterial | `blood-arterial` | `#000000` | `#34141B` | `#FF4258` | `#FF4258` | `#FF4258` | `#FFF3EC` | `#FF4258` | `#FF93AE` | `#E9C9CF` | `#FFE6A3` | `#FFB38A` | `#FF5E90` | `#726565` | 6.2:1 | 3.8:1 |
| Core Blood Clot | `blood-clot` | `#0D0809` | `#401F28` | `#D04A5C` | `#D04A5C` | `#D04A5C` | `#EBDAD6` | `#D04A5C` | `#C08A86` | `#D2B8B4` | `#C9A878` | `#CF8A64` | `#E0707C` | `#73605F` | 4.6:1 | 3.4:1 |
| Core Blood Bone | `blood-bone` | `#000000` | `#34141B` | `#DC1F3A` | `#DC1F3A` | `#DC1F3A` | `#FFFFFF` | `#DC1F3A` | `#A8A195` | `#D8D4CB` | `#C9C2B2` | `#C9C2B2` | `#DC1F3A` | `#686868` | 4.3:1 | 3.8:1 |
| Core Blood Moon | `blood-moon` | `#000000` | `#2E1A24` | `#F0384F` | `#F0384F` | `#F0384F` | `#F4F2EE` | `#F0384F` | `#8FB0C8` | `#B9C4CE` | `#E0C48A` | `#E59A6B` | `#F59AAE` | `#626A73` | 5.4:1 | 3.8:1 |

## Abyss family

Ocean blue over black, with pearl text and **no italics**. Abyss and Abyss Black share the same syntax colors; the others move the balance. Every syntax color, comments included, has 4.5:1 or more against `bg`.

This family also changes which color each syntax role uses:

| Color | Roles |
|---|---|
| `fg_3` | comment |
| `abyss_keyword` | keyword, control, storage, tag, heading |
| `abyss_punct` | operator, punctuation |
| `abyss_func` | function |
| `abyss_type` | type, module, attribute, type_param |
| `abyss_prop` | property, key, readonly |
| `abyss_special` | decorator, regex, escape |
| `abyss_string` | string |
| `abyss_number` | number, enum_member |
| `abyss_const` | boolean, constant, self, link |
| `fg` | variable, parameter |

| Theme | Name | `bg` | `bg_4` (selection) | Accent | keyword | control | function | storage | type | property | string | number | constant | comment | Contrast of keyword | Contrast of comment |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Core Abyss | `abyss` | `#0A0A0A` | `#16323D` | `#5FB8CF` | `#5FB8CF` | `#5FB8CF` | `#F0FAFA` | `#5FB8CF` | `#8FA8E0` | `#BFD2D6` | `#93CDB0` | `#E6B673` | `#F09A85` | `#728187` | 8.7:1 | 4.9:1 |
| Core Abyss Black | `abyss-black` | `#000000` | `#14303A` | `#5FB8CF` | `#5FB8CF` | `#5FB8CF` | `#F0FAFA` | `#5FB8CF` | `#8FA8E0` | `#BFD2D6` | `#93CDB0` | `#E6B673` | `#F09A85` | `#6F7E83` | 9.2:1 | 5.0:1 |
| Core Abyss Reef | `abyss-reef` | `#000000` | `#14303A` | `#35CBEA` | `#35CBEA` | `#35CBEA` | `#F2FEFF` | `#35CBEA` | `#86AEFF` | `#BDE0E8` | `#7FE3B4` | `#FFCB6B` | `#FF8F8A` | `#6F7E83` | 10.9:1 | 5.0:1 |
| Core Abyss Drift | `abyss-drift` | `#080D10` | `#1D3A47` | `#74A9BA` | `#74A9BA` | `#74A9BA` | `#E2EBED` | `#74A9BA` | `#8FA3C9` | `#B4C5CA` | `#97BBA6` | `#CDAE82` | `#D69C90` | `#74858C` | 7.6:1 | 5.1:1 |
| Core Abyss Pearl | `abyss-pearl` | `#000000` | `#14303A` | `#5FB8CF` | `#5FB8CF` | `#5FB8CF` | `#FFFFFF` | `#5FB8CF` | `#A3B2BA` | `#D3DDE0` | `#C9D3D0` | `#C9D3D0` | `#5FB8CF` | `#6F7E83` | 9.2:1 | 5.0:1 |
| Core Abyss Lantern | `abyss-lantern` | `#000000` | `#14303A` | `#4FB3C8` | `#4FB3C8` | `#4FB3C8` | `#FFF7E6` | `#4FB3C8` | `#82BFD0` | `#D6D2C4` | `#F2C063` | `#F0955A` | `#F2806E` | `#6F7E83` | 8.6:1 | 5.0:1 |
