"""VS Code syntax highlighting: TextMate scopes and semantic tokens mapped to palette roles."""
from ...theme import Theme


def rule(name: str, scope: list[str], settings: dict) -> dict:
    return {"name": name, "scope": scope, "settings": settings}


def token_colors(theme: Theme) -> list[dict]:
    """The `tokenColors` block: TextMate scopes."""
    colors, git = theme.colors, theme.git

    def syn(role: str) -> dict:
        color, style = theme.syntax[role]
        return {"foreground": colors[color], **({"fontStyle": style} if style else {})}

    return [
        rule("Comments", ["comment", "punctuation.definition.comment", "string.comment"], syn("comment")),
        rule("Doc tags in comments", ["comment keyword.other", "comment storage.type", "comment.block.documentation entity.name.type"], {"foreground": colors["fg_2"], "fontStyle": "italic"}),

        rule("Strings", ["string", "string.quoted", "string.template", "markup.inline.raw.string"], syn("string")),
        rule("String delimiters", ["punctuation.definition.string"], syn("string")),
        rule("Escapes", ["constant.character.escape", "constant.character.entity", "constant.character.format.placeholder"], syn("escape")),
        rule("Regex", ["string.regexp", "source.regexp"], syn("regex")),
        rule("Interpolation (content back to normal)", ["meta.embedded", "meta.template.expression", "source.groovy.embedded"], {"foreground": colors["fg"]}),
        rule("Interpolation (delimiters)", ["punctuation.definition.template-expression", "punctuation.section.embedded", "punctuation.definition.interpolation"], syn("keyword")),

        rule("Numbers", ["constant.numeric", "keyword.other.unit"], syn("number")),
        rule("Booleans", ["constant.language.boolean"], syn("boolean")),
        rule("Language constants", ["constant.language", "support.constant", "constant.language.null", "constant.language.undefined"], syn("constant")),
        rule("User constants", ["variable.other.constant", "variable.other.enummember", "constant.other.enum"], syn("enum_member")),

        rule("Keywords", ["keyword", "keyword.other", "modifier", "constant.keyword"], syn("keyword")),
        rule("Control flow", ["keyword.control", "keyword.control.import", "keyword.control.export", "keyword.control.from", "keyword.control.flow"], syn("control")),
        rule("Operators", ["keyword.operator", "keyword.operator.new", "keyword.operator.expression"], syn("operator")),
        rule("Word operators", ["keyword.operator.logical.python", "keyword.operator.word"], syn("keyword")),
        rule("Declarations (storage)", ["storage", "storage.type", "storage.modifier", "storage.control", "keyword.declaration", "keyword.function", "keyword.type"], syn("storage")),
        rule("Punctuation", ["punctuation", "meta.brace", "punctuation.separator", "punctuation.terminator", "punctuation.accessor"], syn("punctuation")),

        rule("Variables", ["variable", "variable.other", "variable.other.readwrite", "meta.definition.variable", "support.variable"], syn("variable")),
        rule("Parameters", ["variable.parameter", "meta.parameter variable", "variable.parameter.function"], syn("parameter")),
        rule("self / this", ["variable.language", "variable.language.this", "variable.language.self", "variable.parameter.function.language.special.self", "variable.language.special.self"], syn("self")),

        rule("Functions", ["entity.name.function", "support.function", "meta.function-call entity.name.function", "entity.name.function.call", "support.function.builtin", "meta.function-call.generic"], syn("function")),
        rule("Methods", ["entity.name.function.member", "entity.name.method", "meta.method entity.name.function", "meta.method-call entity.name.function"], syn("function")),
        rule("Constructors", ["entity.name.function.constructor", "meta.class.constructor entity.name.function"], syn("type")),

        rule("Types and classes", ["entity.name.type", "entity.name.class", "entity.name.struct", "entity.name.enum", "entity.name.interface", "entity.other.inherited-class", "support.type", "support.class", "entity.name.type.class", "storage.type.primitive", "storage.type.built-in", "support.class.component", "storage.type.cs", "storage.type.java"], syn("type")),
        rule("Type parameters", ["entity.name.type.parameter", "meta.type.parameters entity.name.type"], syn("type_param")),
        rule("Namespaces and modules", ["entity.name.namespace", "entity.name.module", "support.module", "support.node", "entity.name.package", "storage.modifier.package", "storage.modifier.import"], syn("module")),

        rule("Properties", ["variable.other.property", "variable.other.object.property", "variable.object.property", "meta.property-name", "support.variable.property", "meta.field.declaration", "entity.name.variable.field", "meta.member.access"], syn("property")),
        rule("Object before member access", ["variable.other.object"], syn("variable")),
        rule("Object keys", ["meta.object-literal.key", "meta.object-literal.key string", "support.type.property-name", "entity.name.tag.yaml", "keyword.other.definition.ini", "entity.name.tag.toml", "support.type.property-name.toml"], syn("key")),

        rule("Decorators / annotations", ["meta.decorator", "entity.name.function.decorator", "punctuation.decorator", "storage.type.annotation", "meta.attribute", "entity.name.function.macro", "support.function.macro"], syn("decorator")),

        rule("Tags (HTML/JSX/XML)", ["entity.name.tag", "meta.tag.sgml"], syn("tag")),
        rule("JSX components", ["entity.name.tag.component", "support.class.component.jsx", "support.class.component.tsx"], syn("type")),
        rule("Tag delimiters", ["punctuation.definition.tag", "meta.tag punctuation"], syn("punctuation")),
        rule("Attributes", ["entity.other.attribute-name"], syn("attribute")),
        rule("HTML entities", ["constant.character.entity.html", "punctuation.definition.entity.html"], syn("escape")),
        rule("JSX text", ["meta.jsx.children", "JSXNested"], {"foreground": colors["fg"]}),

        rule("CSS: class selectors", ["entity.other.attribute-name.class.css", "entity.other.attribute-name.class"], syn("type")),
        rule("CSS: id", ["entity.other.attribute-name.id"], syn("number")),
        rule("CSS: pseudo-classes", ["entity.other.attribute-name.pseudo-class", "entity.other.attribute-name.pseudo-element"], syn("attribute")),
        rule("CSS: tag", ["source.css entity.name.tag", "source.scss entity.name.tag", "source.less entity.name.tag"], syn("tag")),
        rule("CSS: properties", ["support.type.property-name.css", "support.type.property-name.scss", "support.type.property-name.less", "support.type.vendored.property-name"], {"foreground": colors["steel"]}),
        rule("CSS: values", ["support.constant.property-value", "support.constant.font-name", "support.constant.color", "constant.other.color"], syn("constant")),
        rule("CSS: variables", ["variable.css", "variable.scss", "variable.argument.css", "variable.other.less"], syn("variable")),
        rule("CSS: at-rules", ["keyword.control.at-rule", "punctuation.definition.keyword.css"], syn("storage")),

        rule("JSON: key level 0", ["source.json meta.structure.dictionary.json support.type.property-name.json"], {"foreground": colors["purple"]}),
        rule("JSON: key level 1", ["source.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json support.type.property-name.json"], {"foreground": colors["yellow"]}),
        rule("JSON: key level 2", ["source.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json support.type.property-name.json"], {"foreground": colors["orange"]}),
        rule("JSON: key level 3", ["source.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json support.type.property-name.json"], {"foreground": colors["red"]}),
        rule("JSON: key level 4+", ["source.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json support.type.property-name.json"], {"foreground": colors["blue"]}),
        rule("JSON: constants", ["constant.language.json"], syn("constant")),

        rule("Markdown: headings", ["markup.heading", "markup.heading entity.name", "entity.name.section.markdown", "punctuation.definition.heading.markdown"], syn("heading")),
        rule("Markdown: H1", ["heading.1.markdown entity.name", "markup.heading.setext.1"], {"foreground": colors["teal"], "fontStyle": "bold"}),
        rule("Markdown: bold", ["markup.bold"], {"foreground": colors["red"], "fontStyle": "bold"}),
        rule("Markdown: italic", ["markup.italic"], {"foreground": colors["red"], "fontStyle": "italic"}),
        rule("Markdown: bold italic", ["markup.bold markup.italic", "markup.italic markup.bold"], {"foreground": colors["red"], "fontStyle": "italic bold"}),
        rule("Markdown: strikethrough", ["markup.strikethrough"], {"foreground": colors["fg_2"], "fontStyle": "strikethrough"}),
        rule("Markdown: links", ["markup.underline.link", "string.other.link", "meta.link.inline", "meta.link.reference", "meta.image.inline"], syn("link")),
        rule("Markdown: link text", ["string.other.link.title.markdown", "string.other.link.description.markdown"], {"foreground": colors["red"]}),
        rule("Markdown: code", ["markup.inline.raw", "markup.fenced_code.block.markdown punctuation.definition.markdown", "markup.raw.block"], syn("string")),
        rule("Markdown: code block language", ["fenced_code.block.language"], {"foreground": colors["fg_2"]}),
        rule("Markdown: lists", ["punctuation.definition.list.begin.markdown", "beginning.punctuation.definition.list.markdown", "markup.list punctuation"], syn("punctuation")),
        rule("Markdown: blockquote", ["markup.quote"], {"foreground": colors["fg_2"], "fontStyle": "italic"}),
        rule("Markdown: blockquote marker", ["punctuation.definition.quote.begin.markdown"], syn("boolean")),
        rule("Markdown: separator", ["meta.separator.markdown"], {"foreground": colors["fg_3"]}),

        rule("Diff: inserted", ["markup.inserted", "meta.diff.header.to-file", "punctuation.definition.inserted"], {"foreground": git["added"]}),
        rule("Diff: deleted", ["markup.deleted", "meta.diff.header.from-file", "punctuation.definition.deleted"], {"foreground": git["deleted"]}),
        rule("Diff: changed", ["markup.changed", "punctuation.definition.changed"], {"foreground": git["modified"]}),
        rule("Diff: range", ["meta.diff.range", "meta.diff.header"], {"foreground": colors["purple"]}),
        rule("Underline", ["markup.underline"], {"fontStyle": "underline"}),

        rule("INI/TOML: sections", ["entity.name.section.group-title.ini", "entity.name.section.toml", "support.type.property-name.table.toml"], syn("keyword")),
        rule("Shell: variables", ["variable.other.normal.shell", "variable.other.special.shell", "variable.other.positional.shell"], syn("variable")),
        rule("Shell: commands", ["support.function.builtin.shell", "entity.name.command.shell"], syn("function")),
        rule("Python: format placeholders", ["constant.character.format.placeholder.other.python", "storage.type.format.python"], syn("number")),
        rule("Python: f-string prefix", ["storage.type.string.python"], syn("storage")),
        rule("Rust: lifetimes", ["entity.name.type.lifetime", "storage.modifier.lifetime"], syn("type_param")),
        rule("Rust/C: preprocessor", ["meta.preprocessor", "keyword.control.directive", "entity.name.function.preprocessor"], syn("decorator")),
        rule("Go: packages", ["entity.name.package.go", "entity.name.import.go"], syn("module")),
        rule("Placeholders", ["constant.other.placeholder"], syn("number")),
        rule("Invalid", ["invalid", "invalid.illegal"], {"foreground": colors["red"], "fontStyle": "underline"}),
        rule("Deprecated", ["invalid.deprecated"], {"foreground": colors["fg_2"], "fontStyle": "strikethrough"}),
    ]


def semantic_token_colors(theme: Theme) -> dict:
    """The `semanticTokenColors` block: tokens reported by language servers."""

    def rc(role: str) -> str:
        return theme.role(role)

    def rci(role: str) -> dict:
        return {"foreground": rc(role), "italic": True}

    return {
        "namespace": rc("module"),
        "module": rc("module"),
        "class": rc("type"),
        "class.defaultLibrary": rc("type"),
        "struct": rc("type"),
        "interface": rc("type"),
        "enum": rc("type"),
        "type": rc("type"),
        "type.defaultLibrary": rc("type"),
        "typeParameter": rc("type_param"),
        "builtinType": rc("type"),
        "function": rc("function"),
        "function.defaultLibrary": rc("function"),
        "method": rc("function"),
        "method.defaultLibrary": rc("function"),
        "macro": rci("decorator"),
        "decorator": rci("decorator"),
        "variable": rc("variable"),
        "variable.defaultLibrary": rc("variable"),
        "variable.readonly": rc("variable"),
        "variable.constant": rc("variable"),
        "parameter": rci("parameter"),
        "selfParameter": rci("self"),
        "selfKeyword": rci("self"),
        "property": rc("property"),
        "property.readonly": rc("readonly"),
        "enumMember": rc("enum_member"),
        "event": rc("number"),
        "label": rc("keyword"),
        "keyword": rc("keyword"),
        "string": rc("string"),
        "number": rc("number"),
        "boolean": rc("boolean"),
        "regexp": rc("regex"),
        "operator": rc("operator"),
        "comment": rci("comment"),
        "lifetime": rc("number"),
        "*.deprecated": {"strikethrough": True},
    }
