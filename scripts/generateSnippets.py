#!/usr/bin/env python3
"""Generate the VS Code snippets and the catalog of the MCP server from the macros
in EIP_Elements.puml.

Run: python3 scripts/generateSnippets.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "EIP_Elements.puml"
SNIPPETS = ROOT / "snippets" / "eip-plantuml.code-snippets"
EXTENSION = ROOT / "vscode" / "snippets" / "eip-plantuml.json"
CATALOG = ROOT / "vscode" / "data" / "catalog.json"
DIST_URL = ("https://raw.githubusercontent.com/plantuml-stdlib/EIP-PlantUML/"
            "main/dist/EIP-PlantUML.puml")
MESSAGE_TYPES = ["event_message", "document_message", "command_message"]

SECTION = re.compile(r"^\s*#{3,} +(\w[\w ]*?) +#{3,}")
PATTERN = re.compile(r"^/'\s*EIP Pattern: (.*?)\s*$")
LINK = re.compile(r"(/patterns/messaging/\w+\.html)")
MACRO = re.compile(r"^!(?:definelong|define|procedure)\s+(\w+)\(([^)]*)\)")


def words(macro):
    """P2PChannel -> P2P Channel, LAYOUT_LEFT_RIGHT -> Layout Left Right"""
    if macro.isupper():
        return macro.replace("_", " ").title()
    return re.sub(r"(?<=[a-z])(?=[A-Z])|(?<=[A-Z0-9])(?=[A-Z][a-z])", " ", macro)


def slug(name):
    return name.lower().replace(" ", "-")


def macros(source):
    """Yield name, section and longest parameter list of every macro."""
    found, section = {}, ""
    for line in source.splitlines():
        if match := SECTION.match(line):
            section = match[1].replace("Message Construct", "Message Construction")
        elif match := MACRO.match(line):
            params = [p.split("=")[0].strip(" _$") for p in match[2].split(",") if p.strip()]
            if match[1] not in found or len(params) > len(found[match[1]][1]):
                found[match[1]] = (section, params)
    for macro, (section, params) in found.items():
        yield macro, section, params


def snippet(prefix, body, description):
    return {"scope": "plantuml", "prefix": prefix, "body": body, "description": description}


def arguments(name, params):
    """The arguments of a macro call as fields that the Tab key moves between."""
    first, *rest = name.split(" ")
    defaults = {"alias": first.lower() + "".join(rest), "label": name.replace("Msg", "Message"),
                "width": 300, "lines": 5}
    args = []
    for number, param in enumerate(params, 1):
        if param == "type":
            args.append(f"${{{number}|{','.join(MESSAGE_TYPES)}|}}")
            continue
        if param == "history":  # backslashes are doubled in snippets
            args.append(f'"${{{number}:1. First station\\\\n2. Second station}}"')
            continue
        field = f"${{{number}:{defaults.get(param, param)}}}"
        args.append(f'"{field}"' if param in ("label", "condition") else field)
    return ", ".join(args)


def generate(source):
    result = {"EIP Start": snippet(
        "eip-start",
        ["@startuml", f"!include {DIST_URL}", "", "$0", "", "@enduml"],
        "New diagram that includes EIP-PlantUML")}
    for macro, section, params in macros(source):
        name = words(macro)
        if params[-1:] in (["type"], ["condition"]):  # optional, gets a snippet of its own
            suffix, text = {"type": ("Typed", f"{section}: {name} with the type of its messages"),
                            "condition": ("Condition", f"EIP-PlantUML: {name} with a condition"),
                            }[params[-1]]
            result[f"EIP {name} {suffix}"] = snippet(
                f"eip-{slug(name)}-{slug(suffix)}", f"{macro}({arguments(name, params)})", text)
            params = params[:-1]
        is_pattern = "alias" in params
        result[f"EIP {name}"] = snippet(
            f"eip-{slug(name)}", f"{macro}({arguments(name, params)})",
            f"{section}: {name}" if is_pattern else f"EIP-PlantUML: {name}")
    # Not a macro, but a sprite that is added to other patterns.
    result["EIP Claim Check"] = snippet(
        "eip-claim-check", r"<<\$claim_check>>",
        "Message Transformation: Claim Check, goes behind another pattern")
    return result


def render(source):
    return json.dumps(generate(source), indent=2, ensure_ascii=False) + "\n"


def render_extension(source):
    """The same snippets for the extension, where package.json names the language."""
    result = generate(source)
    for item in result.values():
        del item["scope"]
    return json.dumps(result, indent=2, ensure_ascii=False) + "\n"


def plain(body):
    """A snippet body as it looks after it was inserted."""
    body = re.sub(r"\$\{\d+\|([^,|]*)[^}]*\}", r"\1", body)
    return re.sub(r"\$\{\d+:([^}]*)\}", r"\1", body).replace("\\\\", "\\")


def catalog(source):
    """All macros with their variants, for the MCP server of the extension."""
    origins, variants, pattern, link = {}, {}, None, None
    for line in source.splitlines():
        if line.startswith("/'"):
            pattern = link = None
        if match := PATTERN.match(line):
            pattern = match[1]
        elif match := LINK.search(line):
            link = "https://www.enterpriseintegrationpatterns.com" + match[1]
        elif match := MACRO.match(line):
            params = [p.strip(" _$") for p in match[2].split(",") if p.strip()]
            origins[match[1]] = (pattern, link)
            # A procedure has one definition, its optional parameters have a default.
            required = [p for p in params if "=" not in p]
            for count in range(len(required), len(params) + 1):
                variants.setdefault(match[1], []).append(
                    [p.split("=")[0] for p in params[:count]])
    result = []
    for macro, section, params in macros(source):
        is_pattern = "alias" in params
        pattern, link = origins[macro] if is_pattern else (words(macro), None)
        entry = {"macro": macro, "pattern": pattern,
                 "category": section if is_pattern else "Helpers",
                 "variants": variants[macro],
                 "example": plain(f"{macro}({arguments(words(macro), params)})")}
        if link:
            entry["link"] = link
        result.append(entry)
    return result


def render_catalog(source):
    sprites = sorted(path.stem for path in (ROOT / "sprites").glob("*.puml"))
    return json.dumps({"include": DIST_URL, "sprites": sprites, "macros": catalog(source)},
                      indent=2, ensure_ascii=False) + "\n"


if __name__ == "__main__":
    source = SOURCE.read_text(encoding="utf-8")
    text = render(source)
    for path, content in [(SNIPPETS, text), (EXTENSION, render_extension(source)),
                          (CATALOG, render_catalog(source))]:
        path.parent.mkdir(exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print(f"{len(json.loads(text))} snippets written to {SNIPPETS.relative_to(ROOT)} "
          f"and {EXTENSION.relative_to(ROOT)}, "
          f"{len(catalog(source))} macros to {CATALOG.relative_to(ROOT)}")
