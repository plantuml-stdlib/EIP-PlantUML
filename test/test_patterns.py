#!/usr/bin/env python3
"""Tests for the EIP-PlantUML macros. Needs Python 3 and Java, but no Graphviz.

Run all:   python3 test/test_patterns.py
Run some:  python3 test/test_patterns.py -k label

The rendering tests need scripts/plantuml.jar, or a path in PLANTUML_JAR.
"""
import json
import os
import re
import struct
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "EIP_Elements.puml"
DIST = ROOT / "dist" / "EIP-PlantUML.puml"
SPRITES = ROOT / "sprites"
SNIPPETS = ROOT / "snippets" / "eip-plantuml.code-snippets"
EXTENSION = ROOT / "vscode"
JAR = Path(os.environ.get("PLANTUML_JAR", ROOT / "scripts" / "plantuml.jar")).resolve()

sys.path.insert(0, str(ROOT / "scripts"))
sys.dont_write_bytecode = True
import generateSnippets  # noqa: E402
import mergePuml  # noqa: E402

# macro: (stereotype, sprite or None)
PATTERNS = {
    # Message Construction
    "Message": ("message", "message"),
    "CommandMessage": ("command message", "command_message"),
    "DocumentMessage": ("document message", "document_message"),
    "EventMessage": ("event message", "event_message"),
    "RequestReply": ("request-reply", "request_reply"),
    "ReturnAddress": ("return address", "return_address"),
    "CorrelationIdentifier": ("correlation identifier", "correlation_identifier"),
    "MessageSequence": ("message sequence", "message_sequence"),
    "MessageExpiration": ("message expiration", "message_expiration"),
    # Message Routing
    "Filter": ("filter", "filter"),
    "MessageRouter": ("message router", "message_router"),
    "ContentBasedRouter": ("content-based router", "content_based_router"),
    "MessageFilter": ("message filter", "message_filter"),
    "DynamicRouter": ("dynamic message router", "dynamic_router"),
    "RecipientList": ("recipient list", "recipient_list"),
    "Splitter": ("splitter", "splitter"),
    "Aggregator": ("aggregator", "aggregator"),
    "Resequencer": ("resequencer", "resequencer"),
    "ComposedMessageProcessor": ("composed msg processor", "composed_message_processor"),
    "RoutingSlip": ("routing slip", "routing_slip"),
    "ProcessManager": ("process manager", "process_manager"),
    "MessageBroker": ("message broker", "message_broker"),
    # Message Transformation
    "MessageTranslator": ("message translator", "message_translator"),
    "Wrapper": ("wrapper", "wrapper"),
    "Unwrapper": ("unwrapper", "unwrapper"),
    "DataEnricher": ("data enricher", "data_enricher"),
    "ContentFilter": ("content filter", "content_filter"),
    "Normalizer": ("normalizer", "normalizer"),
    # Messaging Endpoints
    "MessageEndpoint": ("message endpoint", "message_endpoint"),
    "MessagingGateway": ("messaging gateway", "messaging_gateway"),
    "MessagingMapper": ("messaging mapper", "messaging_mapper"),
    "TransactionalProducer": ("transactional producer", "transactional_producer"),
    "TransactionalConsumer": ("transactional consumer", "transactional_consumer"),
    "PollingConsumer": ("polling consumer", "polling_consumer"),
    "EventDrivenConsumer": ("event-driven consumer", "eventdriven_consumer"),
    "CompetingConsumers": ("competing consumers", "competing_consumers"),
    "MessageDispatcher": ("message dispatcher", "message_dispatcher"),
    "SelectiveConsumer": ("selective consumer", "selective_consumer"),
    "DurableSubscriber": ("durable subscriber", "durable_subscriber"),
    "NonDurableSubscriber": ("non-durable subscriber", "nondurable_subscriber"),
    "ServiceActivator": ("service activator", "service_activator"),
    # Messaging Channels
    "MsgChannel": ("message channel", "queue"),
    "P2PChannel": ("point-to-point channel", "p2p_channel"),
    "PubSubChannel": ("publish-subscribe channel", "pubsub_channel"),
    "DatatypeChannel": ("datatype channel", "datatype_channel"),
    "InvalidMsgChannel": ("invalid message channel", "invalid_message_channel"),
    "DeadLetterChannel": ("dead letter channel", "dead_letter_queue"),
    "GuaranteedDelivery": ("guaranteed delivery", "guaranteed_delivery"),
    "ChannelAdapter": ("channel adapter", "channel_adapter"),
    "ChannelAdapterLeft": ("channel adapter left", "channel_adapter_left"),
    "ChannelAdapterRight": ("channel adapter right", "channel_adapter_right"),
    "MsgBridge": ("messaging bridge", "bridge"),
    "MsgBus": ("message bus", "message_bus"),
    "MsgBusHorizontal": ("message bus", None),
    "MsgBusVertical": ("message bus", None),
    # System Management
    "ControlBus": ("control bus", "control_bus"),
    "Detour": ("detour", "detour"),
    "WireTap": ("wire tap", "wire_tap"),
    "MessageHistory": ("message history", "message"),
    "MessageStore": ("message store", "message_store"),
    "SmartProxy": ("smart proxy", "smart_proxy"),
    "TestMessage": ("test message", "test_message"),
    "ChannelPurger": ("channel purger", "channel_purger"),
}
NEEDS_TARGET = {"DynamicRouter", "DataEnricher"}  # last argument is a linked element
HISTORY = ["Station A", "Station B"]              # last argument of MessageHistory
NO_LABEL = {"ControlBus"}
NO_BOX = {"ControlBus", "MessageStore"}           # only the image, never the stereotype
HELPERS = {"Send", "Pipe", "NextTo", "Route", "LAYOUT_LEFT_RIGHT", "HIDE_STEREOTYPES"}
LABEL = "Sample42"


def call(macro, alias, label=None):
    args = [alias]
    if label:
        args.append(f'"{label}"')
    if macro in NEEDS_TARGET:
        args.append("target")
    if macro == "MessageHistory":
        args.append('"' + "\\n".join(HISTORY) + '"')
    return f"{macro}({', '.join(args)})"


def expand(body):
    """The text VS Code inserts for a snippet if all defaults are kept."""
    text = body if isinstance(body, str) else "\n".join(body)
    text = re.sub(r"\$\{\d+:([^}]*)\}", r"\1", text)
    text = re.sub(r"\$\{\d+\|([^,|]*)[^}]*\}", r"\1", text)  # first choice of a list
    return re.sub(r"(?<!\\)\$\d", "", text).replace("\\$", "$").replace("\\\\", "\\")


def snippets():
    return json.loads(SNIPPETS.read_text(encoding="utf-8"))


def diagrams():
    """Name and body of every diagram the rendering tests look at."""
    result = {}
    for macro, (_, sprite) in PATTERNS.items():
        lines = ['rectangle "Target" as target', call(macro, "plain")]
        if macro not in NO_LABEL:
            lines.append(call(macro, "labelled", LABEL))
        result[f"hidden_{macro}"] = "\n".join(lines + ["HIDE_STEREOTYPES()"])
        if sprite:
            # Same background as the element, so that the images are comparable.
            color = " #transparent" if macro in NO_BOX else ""
            lines.append(f'rectangle "<${sprite}>" as reference{color}')
        result[f"pattern_{macro}"] = "\n".join(lines)
    pair = 'Message(a, "A")\nMsgChannel(b, "B")\n'
    result["send"] = pair + "Send(a, b)"
    result["pipe"] = pair + "Pipe(a, b)"
    result["left_right"] = "LAYOUT_LEFT_RIGHT()\n" + pair + "Send(a, b)"
    items = ('Splitter(splitter)\nMessage(item1)\nMessage(item2)\nMessage(item3)\n'
             "Send(splitter, item1)\nNextTo(item1, item2)\nNextTo(item2, item3)")
    result["next_to"] = items
    result["next_to_left_right"] = "LAYOUT_LEFT_RIGHT()\n" + items
    result["bus_size"] = (
        'Message(message)\nMsgBusHorizontal(narrow, "Bus", 200)\n'
        'MsgBusHorizontal(wide, "Bus", 400)\nMsgBusVertical(short, "Bus", 1)\n'
        'MsgBusVertical(tall, "Bus", 8)')
    result["route"] = (
        "ContentBasedRouter(router)\n" + pair + "Route(router, a, event_message)\n"
        f'Route(router, b, document_message, "{LABEL} > 1")')
    result["datatype_channel_type"] = (
        'DatatypeChannel(plain, "Plain")\n'
        f'DatatypeChannel(typed, "{LABEL}", event_message)\nEventMessage(event)')
    result["claim_check"] = (
        "ContentFilter(as_stereotype) <<$claim_check>>\n"
        'ContentFilter(as_label, "<$claim_check>")\n'
        f'ContentFilter(as_both, "{LABEL} <$claim_check>")')
    targets = "".join(f'rectangle "{name}" as {name}\n'
                      for name in ["from", "to", "first", "second",
                                   "rulebase", "datasource"])
    for name, snippet in snippets().items():
        if name not in ("EIP Start", "EIP Claim Check"):
            result[f"snippet_{snippet['prefix']}"] = targets + expand(snippet["body"])
    result["snippet_eip-claim-check"] = (
        "ContentFilter(filter) " + expand(snippets()["EIP Claim Check"]["body"]))
    return result


class Svg:
    """The parts of a rendered diagram that the tests need."""

    def __init__(self, path):
        self.entities, self.links, ids = {}, [], {}
        for group in ET.parse(path).getroot().iterfind(".//{*}g"):
            if group.get("class") == "entity":
                shape = group.find("{*}rect")
                if shape is None:  # the pipe and the cylinder of the message buses
                    shape = group.find("{*}path")
                numbers = [float(n) for n in re.findall(r"[-\d.]+", shape.get("d", ""))]
                left, top = numbers[::2], numbers[1::2]
                name = group.get("data-qualified-name")
                ids[group.get("id")] = name
                self.entities[name] = {
                    "texts": [(t.text or "").strip() for t in group.iterfind(".//{*}text")],
                    "images": [i.get("{http://www.w3.org/1999/xlink}href")
                               for i in group.iterfind(".//{*}image")],
                    "style": f"{shape.get('fill')} {shape.get('style')}",
                    "x": float(shape.get("x") or min(left)),
                    "y": float(shape.get("y") or min(top)),
                    "width": float(shape.get("width") or max(left) - min(left)),
                    "height": float(shape.get("height") or max(top) - min(top)),
                }
            elif group.get("class") == "link":
                self.links.append({
                    "ends": (group.get("data-entity-1"), group.get("data-entity-2")),
                    "arrow": group.find("{*}polygon") is not None,
                    "texts": [t.text for t in group.iterfind(".//{*}text")],
                    "images": [i.get("{http://www.w3.org/1999/xlink}href")
                               for i in group.iterfind(".//{*}image")],
                })
        for link in self.links:
            link["ends"] = tuple(ids.get(end) for end in link["ends"])


def stereotypes(element):
    return [t for t in element["texts"] if t.startswith("«")]


def labels(element):
    return [t for t in element["texts"] if t and not t.startswith("«")]


class RenderingTest(unittest.TestCase):
    """Renders the generated dist file, which is what users include."""

    @classmethod
    def setUpClass(cls):
        if not JAR.is_file():
            raise unittest.SkipTest(f"{JAR} not found")
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.folder = Path(tmp.name)
        for name, body in diagrams().items():
            (cls.folder / f"{name}.puml").write_text(
                f"@startuml\n!pragma layout smetana\n!include {DIST}\n{body}\n@enduml\n",
                encoding="utf-8")
        # One Java process for all diagrams: starting one per diagram is slow.
        run = subprocess.run(
            ["java", "-Djava.awt.headless=true", "-jar", str(JAR),
             "-tsvg", "-nbthread", "auto", str(cls.folder)],
            capture_output=True, text=True, timeout=300)
        cls.output = run.stdout + run.stderr
        cls.exit_code = run.returncode

    def svg(self, name):
        path = self.folder / f"{name}.svg"
        self.assertTrue(path.is_file(), f"{name} was not rendered\n{self.output}")
        return Svg(path)

    def check_each(self, prefix, check):
        """Call check(macro, alias, entities) for every variant of every pattern."""
        for macro in PATTERNS:
            for alias in ["plain"] + ([] if macro in NO_LABEL else ["labelled"]):
                with self.subTest(macro=macro, variant=alias):
                    entities = self.svg(f"{prefix}_{macro}").entities
                    self.assertIn(alias, entities, "syntax error or missing macro")
                    check(macro, alias, entities)

    def test_no_syntax_errors(self):
        self.assertEqual(self.exit_code, 0, self.output)

    def test_stereotype(self):
        def check(macro, alias, entities):
            expected = [] if macro in NO_BOX else [f"«{PATTERNS[macro][0]}»"]
            self.assertEqual(stereotypes(entities[alias]), expected)
        self.check_each("pattern", check)

    def test_box(self):
        def check(macro, alias, entities):
            style = entities[alias]["style"]
            if macro in NO_BOX:
                self.assertRegex(style, r"^none .*stroke:none")
            else:
                self.assertNotIn("none", style)
        self.check_each("pattern", check)

    def test_label(self):
        def check(macro, alias, entities):
            expected = [LABEL] if alias == "labelled" else []
            if macro == "MessageHistory":
                expected = expected + HISTORY
            self.assertEqual(labels(entities[alias]), expected)
        self.check_each("pattern", check)

    def test_sprite(self):
        def check(macro, alias, entities):
            sprite, images = PATTERNS[macro][1], entities[alias]["images"]
            expected = entities["reference"]["images"] if sprite else []
            self.assertEqual(len(images), len(expected))
            # Not assertEqual, which would print the image data.
            self.assertTrue(images == expected, f"does not show sprite {sprite}")
        self.check_each("pattern", check)

    def test_hide_stereotypes(self):
        def check(macro, alias, entities):
            self.assertEqual(stereotypes(entities[alias]), [])
        self.check_each("hidden", check)

    def test_linked_target(self):
        for macro in PATTERNS:
            with self.subTest(macro=macro):
                ends = [link["ends"] for link in self.svg(f"pattern_{macro}").links]
                expected = [("plain", "target"), ("labelled", "target")]
                self.assertEqual(ends, expected if macro in NEEDS_TARGET else [])

    def test_send(self):
        self.assertEqual(self.svg("send").links,
                         [{"ends": ("a", "b"), "arrow": True, "texts": [], "images": []}])

    def test_pipe(self):
        self.assertEqual(self.svg("pipe").links,
                         [{"ends": ("a", "b"), "arrow": True, "texts": ["Pipe"], "images": []}])

    def test_layout_direction(self):
        default, horizontal = self.svg("send").entities, self.svg("left_right").entities
        self.assertGreater(default["b"]["y"], default["a"]["y"] + 50)
        self.assertGreater(horizontal["b"]["x"], horizontal["a"]["x"] + 50)

    def test_next_to(self):
        for name, same, rising in [("next_to", "y", "x"), ("next_to_left_right", "x", "y")]:
            with self.subTest(diagram=name):
                svg = self.svg(name)
                items = [svg.entities[f"item{number}"] for number in (1, 2, 3)]
                self.assertEqual(len({item[same] for item in items}), 1)
                positions = [item[rising] for item in items]
                self.assertEqual(positions, sorted(set(positions)))
                self.assertEqual([link["ends"] for link in svg.links if link["arrow"]],
                                 [("splitter", "item1")])

    def test_bus_size(self):
        entities = self.svg("bus_size").entities
        for alias, width in [("narrow", 200), ("wide", 400)]:
            self.assertAlmostEqual(entities[alias]["width"], width, delta=25)
        self.assertGreater(entities["tall"]["height"], entities["short"]["height"] + 100)
        self.assertLess(entities["message"]["width"], 150, "the bus changes other elements")

    def test_route(self):
        links = self.svg("route").links
        self.assertEqual([link["ends"] for link in links], [("router", "a"), ("router", "b")])
        self.assertEqual(["".join(link["texts"]).split() for link in links],
                         [[], [LABEL, ">", "1"]])
        for link in links:
            self.assertTrue(link["arrow"])
            self.assertEqual(len(link["images"]), 1)
        self.assertTrue(links[0]["images"] != links[1]["images"], "same icon on both arrows")

    def test_route_snippets(self):
        for prefix, texts in [("eip-route", ""), ("eip-route-condition", "condition")]:
            with self.subTest(prefix=prefix):
                link, = self.svg(f"snippet_{prefix}").links
                self.assertEqual("".join(link["texts"]).strip(), texts)
                self.assertEqual(len(link["images"]), 1)

    def test_datatype_channel_type(self):
        for name in ["datatype_channel_type", "snippet_eip-datatype-channel-typed"]:
            with self.subTest(diagram=name):
                entities = self.svg(name).entities
                typed = entities["typed" if "typed" in entities else "datatypeChannel"]
                self.assertEqual(len(typed["images"]), 2)
        entities = self.svg("datatype_channel_type").entities
        images = entities["plain"]["images"] + entities["event"]["images"]
        self.assertTrue(entities["typed"]["images"] == images, "wrong sprites")
        self.assertEqual(labels(entities["typed"]), [LABEL])

    def test_claim_check(self):
        entities = self.svg("claim_check").entities
        for alias, texts in [("as_stereotype", []), ("as_label", []), ("as_both", [LABEL])]:
            with self.subTest(variant=alias):
                element = entities[alias]
                self.assertEqual(len(element["images"]), 2)
                self.assertEqual(labels(element), texts)


    def test_snippets(self):
        for snippet in snippets().values():
            match = re.match(r"(\w+)\(\$\{1:(\w+)\}(?:, \"\$\{2:([^}]*)\}\")?", str(snippet["body"]))
            if not match or match[1] not in PATTERNS:
                continue
            macro, alias, label = match.groups()
            with self.subTest(macro=macro):
                entities = self.svg(f"snippet_{snippet['prefix']}").entities
                self.assertIn(alias, entities, "syntax error or missing macro")
                expected = label or ""
                if macro == "MessageHistory":
                    expected += " 1. First station 2. Second station"
                self.assertEqual(" ".join(labels(entities[alias])), expected)

    def test_claim_check_snippet(self):
        element = self.svg("snippet_eip-claim-check").entities["filter"]
        self.assertEqual(len(element["images"]), 2)


class SourceTest(unittest.TestCase):
    """Checks the files themselves. Needs no Java."""

    @classmethod
    def setUpClass(cls):
        cls.source = SOURCE.read_text(encoding="utf-8")
        cls.dist = DIST.read_text(encoding="utf-8")

    def test_every_macro_is_tested(self):
        found = set(re.findall(r"^!(?:definelong|define|procedure)\s+(\w+)\(",
                               self.source, re.M))
        self.assertEqual(found, set(PATTERNS) | HELPERS)

    def test_every_macro_is_in_readme(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        documented = set(re.findall(r"`(\w+)\(", readme))
        self.assertEqual(set(PATTERNS) - documented, set())

    def test_every_macro_has_a_snippet(self):
        bodies = [str(snippet["body"]) for snippet in snippets().values()]
        found = {body.split("(")[0] for body in bodies if "(" in body}
        self.assertEqual(found, set(PATTERNS) | HELPERS)

    def test_snippets_are_up_to_date(self):
        self.assertEqual(SNIPPETS.read_text(encoding="utf-8"),
                         generateSnippets.render(self.source),
                         "run scripts/generateSnippets.py")

    def test_extension(self):
        package = json.loads((EXTENSION / "package.json").read_text(encoding="utf-8"))
        contribution, = package["contributes"]["snippets"]
        self.assertEqual((EXTENSION / contribution["path"]).read_text(encoding="utf-8"),
                         generateSnippets.render_extension(self.source),
                         "run scripts/generateSnippets.py")
        self.assertEqual((EXTENSION / "data" / "catalog.json").read_text(encoding="utf-8"),
                         generateSnippets.render_catalog(self.source),
                         "run scripts/generateSnippets.py")
        for entry in generateSnippets.catalog(self.source):
            if entry["macro"] in PATTERNS:
                self.assertTrue(entry["pattern"] and entry.get("link"),
                                f"{entry['macro']}: pattern name or link missing in its comment")
        self.assertEqual((EXTENSION / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())
        changes = (EXTENSION / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertEqual(re.search(r"^## (.+)$", changes, re.M)[1], package["version"])
        folders = re.findall(r"extensions/([\w.-]+)/dist",
                             (EXTENSION / "README.md").read_text(encoding="utf-8"))
        self.assertEqual(set(folders),
                         {f"{package['publisher']}.{package['name']}-{package['version']}"})
        size = struct.unpack(">II", (EXTENSION / package["icon"]).read_bytes()[16:24])
        self.assertGreaterEqual(min(size), 128)

    def test_dist_is_up_to_date(self):
        self.assertEqual(self.dist, mergePuml.render(), "run scripts/mergePuml.py")

    def test_sprites_are_distinct(self):
        images = {}
        for path in sorted(SPRITES.glob("*.png")):
            images.setdefault(path.read_bytes(), []).append(path.stem)
        self.assertEqual([names for names in images.values() if len(names) > 1], [])

    def test_sprites_match_png(self):
        self.assertEqual({p.stem for p in SPRITES.glob("*.png")},
                         {p.stem for p in SPRITES.glob("*.puml")})
        for path in sorted(SPRITES.glob("*.puml")):
            with self.subTest(sprite=path.stem):
                match = re.match(r"sprite \$(\w+) \[(\d+)x(\d+)/16z\]",
                                 path.read_text(encoding="utf-8"))
                self.assertIsNotNone(match, "not a sprite definition")
                size = struct.unpack(">II", path.with_suffix(".png").read_bytes()[16:24])
                self.assertEqual((match[1], int(match[2]), int(match[3])),
                                 (path.stem, *size))


if __name__ == "__main__":
    unittest.main()
