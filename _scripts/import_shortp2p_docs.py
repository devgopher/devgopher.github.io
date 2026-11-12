#!/usr/bin/env python3
"""Import ShortP2P docs into Jekyll Markdown pages + docs_nav.yml + SVG assets.

Source (default): D:\\Work\\TorgLink\\ShortP2P\\docs
"""

from __future__ import annotations

import ast
import re
import shutil
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
DEFAULT_DOCS = Path(r"D:\Work\TorgLink\ShortP2P\docs")

LANGS = ("en", "ru", "de", "fr", "es", "zh")

SECTION_STEMS = {
    1: "sec1-identity",
    2: "sec2-transports",
    3: "sec3-session",
    4: "sec4-messages",
    5: "sec5-server",
    6: "sec6-discovery",
}

SECTION_SLUGS = {
    1: "identity",
    2: "transports",
    3: "session",
    4: "application-messages",
    5: "messenger-server",
    6: "discovery",
}

BRANCH_LABELS = {
    "en": {
        "protocol": "Protocol",
        "messages": "Messages",
        "encryption": "Encryption",
        "overview": "Overview",
        "messages_index": "Message types",
        "encryption_index": "Encryption schemes",
    },
    "ru": {
        "protocol": "Протокол",
        "messages": "Сообщения",
        "encryption": "Шифрование",
        "overview": "Обзор",
        "messages_index": "Типы сообщений",
        "encryption_index": "Схемы шифрования",
    },
    "de": {
        "protocol": "Protokoll",
        "messages": "Nachrichten",
        "encryption": "Verschlüsselung",
        "overview": "Überblick",
        "messages_index": "Nachrichtentypen",
        "encryption_index": "Verschlüsselungsschemata",
    },
    "fr": {
        "protocol": "Protocole",
        "messages": "Messages",
        "encryption": "Chiffrement",
        "overview": "Aperçu",
        "messages_index": "Types de messages",
        "encryption_index": "Schémas de chiffrement",
    },
    "es": {
        "protocol": "Protocolo",
        "messages": "Mensajes",
        "encryption": "Cifrado",
        "overview": "Resumen",
        "messages_index": "Tipos de mensaje",
        "encryption_index": "Esquemas de cifrado",
    },
    "zh": {
        "protocol": "协议",
        "messages": "消息",
        "encryption": "加密",
        "overview": "概览",
        "messages_index": "消息类型",
        "encryption_index": "加密方案",
    },
}

EXTRA_HEADINGS = {
    "en": {"BASIC TERMS (no prior cryptography knowledge required)", "FURTHER READING"},
    "ru": {"ОСНОВНЫЕ ПОНЯТИЯ (знание криптографии не требуется)", "ЧТО ЧИТАТЬ ДАЛЬШЕ"},
    "fr": {"NOTIONS DE BASE (aucune connaissance en cryptographie requise)", "POUR ALLER PLUS LOIN"},
    "es": {"CONCEPTOS BÁSICOS (sin conocimiento previo de criptografía)", "PARA SEGUIR LEYENDO"},
    "de": {"GRUNDBEGRIFFE (keine Krypto-Vorkenntnisse nötig)", "WEITERFÜHRENDES"},
    "zh": {"基础概念（无需任何密码学知识）", "延伸阅读"},
}


def home_prefix(lang: str) -> str:
    return "/torglink/" if lang == "en" else f"/torglink/{lang}/"


def protocol_prefix(lang: str) -> str:
    return f"{home_prefix(lang)}protocol/"


def protocol_dir(lang: str) -> Path:
    if lang == "en":
        return SITE / "torglink" / "protocol"
    return SITE / "torglink" / lang / "protocol"


def yaml_escape(value: str) -> str:
    if any(ch in value for ch in (":", "#", "{", "}", "[", "]", ",", "&", "*", "?", "|", ">", "'", '"', "%", "@", "`")):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return value


def slug_from_stem(stem: str) -> str:
    # 01-text -> text ; 01-p2p-session -> p2p-session
    return re.sub(r"^\d+-", "", stem)


def short_title(title: str) -> str:
    # "1. Text — ChatWire kind 0x01" -> "Text"
    t = re.sub(r"^\d+\.\s*", "", title)
    for sep in (" — ", " - ", " – "):
        if sep in t:
            t = t.split(sep, 1)[0]
            break
    return t.strip()


def eval_data_node(node: ast.AST):
    """Evaluate a subset of AST used in ShortP2P doc generators (literals + .strip())."""
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.List):
        return [eval_data_node(elt) for elt in node.elts]
    if isinstance(node, ast.Tuple):
        return tuple(eval_data_node(elt) for elt in node.elts)
    if isinstance(node, ast.Dict):
        return {
            eval_data_node(k): eval_data_node(v)
            for k, v in zip(node.keys, node.values, strict=True)
            if k is not None
        }
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
        if node.func.attr == "strip" and not node.args and not node.keywords:
            value = eval_data_node(node.func.value)
            if isinstance(value, str):
                return value.strip()
    raise ValueError(f"unsupported expression: {ast.dump(node)}")


def load_module_assigns(path: Path, names: set[str]) -> dict:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    out: dict = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in names:
                    out[target.id] = eval_data_node(node.value)
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            if node.target.id in names and node.value is not None:
                out[node.target.id] = eval_data_node(node.value)
        elif isinstance(node, ast.FunctionDef) and node.name in names:
            for stmt in node.body:
                if isinstance(stmt, ast.Return) and stmt.value is not None:
                    out[node.name] = eval_data_node(stmt.value)
                    break
    return out


def numbered_section(line: str) -> int | None:
    match = re.match(r"^([1-6])\)", line)
    return int(match.group(1)) if match else None


def protocol_to_markdown(text: str, lang: str, asset_lang: str) -> tuple[str, list[dict]]:
    """Return markdown body and section nav entries (slug + title)."""
    lines = [ln.rstrip() for ln in text.strip().splitlines()]
    extras = EXTRA_HEADINGS[lang]
    sections: list[dict] = []
    out: list[str] = []
    i = 0
    para: list[str] = []

    def flush_para() -> None:
        nonlocal para
        if para:
            out.append(" ".join(para))
            out.append("")
            para = []

    while i < len(lines):
        line = lines[i]
        if not line.strip():
            flush_para()
            i += 1
            continue

        n = numbered_section(line)
        if n is not None:
            flush_para()
            if out and out[-1] != "":
                out.append("")
            title = line.strip()
            slug = SECTION_SLUGS[n]
            sections.append({"title": title, "slug": slug})
            out.append(f'<h2 id="{slug}">{title}</h2>')
            out.append("")
            stem = SECTION_STEMS[n]
            svg = f"/assets/img/docs/protocol/{stem}.{asset_lang}.svg"
            out.append(f'![{title}]({svg})')
            out.append("")
            i += 1
            continue

        if line.strip() in extras:
            flush_para()
            if out and out[-1] != "":
                out.append("")
            title = line.strip()
            if "READING" in title.upper() or "ЧИТАТЬ" in title or "PLUS LOIN" in title or "SEGUIR" in title or "WEITER" in title or "延伸" in title:
                slug = "further-reading"
            else:
                slug = "basic-terms"
            sections.append({"title": title, "slug": slug})
            out.append(f'<h2 id="{slug}">{title}</h2>')
            out.append("")
            i += 1
            continue

        if line.lstrip().startswith("- "):
            flush_para()
            out.append(line)
            i += 1
            while i < len(lines) and lines[i].startswith("  ") and not lines[i].lstrip().startswith("- "):
                out[-1] = out[-1] + " " + lines[i].strip()
                i += 1
            continue

        para.append(line.strip())
        i += 1

    flush_para()
    return "\n".join(out).strip() + "\n", sections


def write_page(path: Path, *, lang: str, title: str, permalink: str, body: str, doc_kind: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    front = "\n".join(
        [
            "---",
            f"layout: docs",
            f"lang: {lang}",
            f"section: protocol",
            f"title: {title}",
            f"permalink: {permalink}",
            f"doc_kind: {doc_kind}",
            "---",
            "",
        ]
    )
    path.write_text(front + body + "\n", encoding="utf-8")


def copy_svgs(docs_root: Path) -> None:
    dest_root = SITE / "assets" / "img" / "docs"
    mapping = {
        docs_root / "protocol" / "diagrams": dest_root / "protocol",
        docs_root / "messages" / "diagrams": dest_root / "messages",
        docs_root / "encryption" / "diagrams": dest_root / "encryption",
    }
    for src, dst in mapping.items():
        if dst.exists():
            shutil.rmtree(dst)
        dst.mkdir(parents=True, exist_ok=True)
        for svg in src.glob("*.svg"):
            shutil.copy2(svg, dst / svg.name)
        for txt in src.glob("*.txt"):
            if txt.name.lower() == "readme.txt":
                continue
            shutil.copy2(txt, dst / txt.name)


def nav_yaml(tree: dict) -> str:
    lines = ["# Generated by _scripts/import_shortp2p_docs.py — do not edit by hand.", ""]

    def emit_child(node: dict, indent: int) -> None:
        pad = "  " * indent
        lines.append(f"{pad}- title: {yaml_escape(node['title'])}")
        lines.append(f"{pad}  url: {node['url']}")
        kids = node.get("children") or []
        if kids:
            lines.append(f"{pad}  children:")
            for child in kids:
                emit_child(child, indent + 2)

    def emit_root(node: dict, indent: int) -> None:
        pad = "  " * indent
        lines.append(f"{pad}title: {yaml_escape(node['title'])}")
        lines.append(f"{pad}url: {node['url']}")
        kids = node.get("children") or []
        if kids:
            lines.append(f"{pad}children:")
            for child in kids:
                emit_child(child, indent + 1)

    for lang in LANGS:
        lines.append(f"{lang}:")
        emit_root(tree[lang], 1)
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    docs_root = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DOCS
    if not docs_root.is_dir():
        print(f"Docs root not found: {docs_root}", file=sys.stderr)
        return 1

    protocol_py = docs_root / "protocol" / "generate_protocol_docs.py"
    messages_py = docs_root / "messages" / "generate_message_types_docs.py"
    encryption_py = docs_root / "encryption" / "generate_encryption_docs.py"

    proto_funcs = {f"lang_block_{lang}": f"lang_block_{lang}" for lang in LANGS}
    proto_data = load_module_assigns(protocol_py, set(proto_funcs))
    msg_data = load_module_assigns(messages_py, {"TYPES", "TITLE", "STATUS"})
    enc_data = load_module_assigns(encryption_py, {"SCHEMES", "TITLE", "STATUS"})

    types = msg_data["TYPES"]
    schemes = enc_data["SCHEMES"]

    copy_svgs(docs_root)

    # Clear previous generated protocol trees (keep landing index.md files)
    for lang in LANGS:
        base = protocol_dir(lang)
        if base.exists():
            shutil.rmtree(base)

    nav_tree: dict = {}
    protocol_sections_by_lang: dict[str, list[dict]] = {}

    # Protocol overview pages
    for lang in LANGS:
        labels = BRANCH_LABELS[lang]
        text = proto_data[f"lang_block_{lang}"]
        asset_lang = "zh" if lang == "zh" else lang
        body, sections = protocol_to_markdown(text, lang, asset_lang)
        protocol_sections_by_lang[lang] = sections
        prefix = protocol_prefix(lang)
        title = f"ShortP2P — {labels['protocol']}"
        write_page(
            protocol_dir(lang) / "index.md",
            lang=lang,
            title=title,
            permalink=prefix,
            body=body,
            doc_kind="protocol",
        )

    # Messages + encryption pages (English content for all langs)
    for lang in LANGS:
        labels = BRANCH_LABELS[lang]
        prefix = protocol_prefix(lang)
        root = protocol_dir(lang)

        msg_index_lines = [
            f"# {labels['messages_index']}",
            "",
            "Application plaintext types carried inside encrypted ShortP2P channels (English source).",
            "",
        ]
        for item in types:
            slug = slug_from_stem(item["svg"])
            msg_index_lines.append(f"- [{short_title(item['title'])}]({prefix}messages/{slug}/)")
        msg_index_lines.append("")
        write_page(
            root / "messages" / "index.md",
            lang=lang,
            title=f"ShortP2P — {labels['messages']}",
            permalink=f"{prefix}messages/",
            body="\n".join(msg_index_lines),
            doc_kind="messages",
        )

        for item in types:
            slug = slug_from_stem(item["svg"])
            svg = f"/assets/img/docs/messages/{item['svg']}.svg"
            body = "\n".join(
                [
                    f"# {item['title']}",
                    "",
                    f"**{item['name']}**",
                    "",
                    item["description"].strip(),
                    "",
                    f"![{short_title(item['title'])}]({svg})",
                    "",
                    "### Example (unencrypted)",
                    "",
                    "```text",
                    item["example"].strip(),
                    "```",
                    "",
                ]
            )
            write_page(
                root / "messages" / slug / "index.md",
                lang=lang,
                title=short_title(item["title"]),
                permalink=f"{prefix}messages/{slug}/",
                body=body,
                doc_kind="messages",
            )

        enc_index_lines = [
            f"# {labels['encryption_index']}",
            "",
            "Crypto pipelines as diagrams (English source).",
            "",
        ]
        for item in schemes:
            slug = slug_from_stem(item["svg"])
            enc_index_lines.append(f"- [{short_title(item['title'])}]({prefix}encryption/{slug}/)")
        enc_index_lines.append("")
        write_page(
            root / "encryption" / "index.md",
            lang=lang,
            title=f"ShortP2P — {labels['encryption']}",
            permalink=f"{prefix}encryption/",
            body="\n".join(enc_index_lines),
            doc_kind="encryption",
        )

        for item in schemes:
            slug = slug_from_stem(item["svg"])
            svg = f"/assets/img/docs/encryption/{item['svg']}.svg"
            txt_path = docs_root / "encryption" / "diagrams" / f"{item['svg']}.txt"
            txt = txt_path.read_text(encoding="utf-8").strip() if txt_path.exists() else ""
            parts = [
                f"# {item['title']}",
                "",
                item["notes"].strip(),
                "",
                f"![{short_title(item['title'])}]({svg})",
                "",
            ]
            if txt:
                parts.extend(["### Diagram text", "", "```text", txt, "```", ""])
            write_page(
                root / "encryption" / slug / "index.md",
                lang=lang,
                title=short_title(item["title"]),
                permalink=f"{prefix}encryption/{slug}/",
                body="\n".join(parts),
                doc_kind="encryption",
            )

        # Build nav tree for this language
        section_children = []
        for sec in protocol_sections_by_lang[lang]:
            section_children.append(
                {
                    "title": sec["title"],
                    "url": f"{prefix}#{sec['slug']}",
                }
            )

        msg_children = [
            {
                "title": short_title(item["title"]),
                "url": f"{prefix}messages/{slug_from_stem(item['svg'])}/",
            }
            for item in types
        ]
        enc_children = [
            {
                "title": short_title(item["title"]),
                "url": f"{prefix}encryption/{slug_from_stem(item['svg'])}/",
            }
            for item in schemes
        ]

        nav_tree[lang] = {
            "title": labels["protocol"],
            "url": prefix,
            "children": section_children
            + [
                {
                    "title": labels["messages"],
                    "url": f"{prefix}messages/",
                    "children": msg_children,
                },
                {
                    "title": labels["encryption"],
                    "url": f"{prefix}encryption/",
                    "children": enc_children,
                },
            ],
        }

    (SITE / "_data" / "docs_nav.yml").write_text(nav_yaml(nav_tree), encoding="utf-8")
    print(f"Imported docs from {docs_root}")
    print(f"Wrote pages under torglink/**/protocol/ and _data/docs_nav.yml")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
