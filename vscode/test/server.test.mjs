// Talks to the built server like an MCP client. Run: npm test
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { after, before, test } from "node:test";
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const catalog = JSON.parse(readFileSync(new URL("../data/catalog.json", import.meta.url)));
const server = new URL("../dist/server.js", import.meta.url).pathname;
const client = new Client({ name: "test", version: "1.0.0" });

before(() => client.connect(new StdioClientTransport({ command: process.execPath, args: [server] })));
after(() => client.close());

async function call(name, args = {}) {
    const result = await client.callTool({ name, arguments: args });
    return { text: result.content[0].text, isError: result.isError ?? false };
}
const diagram = (...lines) => ["@startuml", `!include ${catalog.include}`, ...lines, "@enduml"].join("\n");
const check = async (...lines) => (await call("check_diagram", { source: diagram(...lines) })).text;

test("offers three read-only tools", async () => {
    const { tools } = await client.listTools();
    assert.deepEqual(tools.map((tool) => tool.name).sort(), ["check_diagram", "get_pattern", "list_patterns"]);
    assert.ok(tools.every((tool) => tool.annotations.readOnlyHint));
});

test("works with a client that negotiates the current protocol version", async () => {
    const modern = new Client({ name: "test", version: "1.0.0" }, { versionNegotiation: { mode: "auto" } });
    await modern.connect(new StdioClientTransport({ command: process.execPath, args: [server] }));
    const { tools } = await modern.listTools();
    assert.equal(modern.getNegotiatedProtocolVersion(), "2026-07-28");
    await modern.close();
    assert.equal(tools.length, 3);
});

test("lists every macro", async () => {
    const { text } = await call("list_patterns");
    for (const { macro } of catalog.macros) assert.match(text, new RegExp(`\\b${macro}\\(`));
});

test("searches by name and category", async () => {
    assert.match((await call("list_patterns", { search: "router" })).text, /DynamicRouter\(alias, label, rulebase\)/);
    assert.match((await call("list_patterns", { search: "Messaging Channels" })).text, /P2PChannel/);
    assert.match((await call("list_patterns", { search: "xyz" })).text, /Nothing matches/);
});

test("finds a pattern under each of its names", async () => {
    for (const name of ["Dynamic Router", "DynamicRouter", "eip-dynamic-router"]) {
        assert.match((await call("get_pattern", { name })).text, /^## DynamicRouter\n/);
    }
    const unknown = await call("get_pattern", { name: "Spliter" });
    assert.ok(unknown.isError);
    assert.match(unknown.text, /Splitter/);
});

test("accepts the example of every macro", async () => {
    for (const { macro, example } of catalog.macros) {
        const text = await check("rectangle from", "rectangle to", "rectangle first", "rectangle second",
            "rectangle rulebase", "database datasource", example);
        assert.match(text, /^No problems/, `${macro}: ${text}`);
    }
});

test("accepts comments, sprites behind a pattern and elements of PlantUML", async () => {
    assert.match(await check("' Splitterr(x)", "/' Foo(a)", "Bar(b) '/", "ContentFilter(f, \"a, (b)\") <<$claim_check>>",
        "queue \"In\" as in", "database db", "Send(in, f)", "Send(f, db)"), /^No problems/);
});

test("reports mistakes with their line", async () => {
    const cases = [
        ["Spliter(s)", /Line 3, error: Spliter is not a macro.*Splitter/],
        ["DynamicRouter(r)", /Line 3, error: DynamicRouter does not take 1 argument.*DynamicRouter\(alias, rulebase\)/],
        ["DynamicRouter(r, \"Router\")", /Line 3, error: The argument rulebase/],
        ["Splitter(s, \"Split)", /Line 3, error: The closing bracket or quote/],
        ["Send(a, b)", /Line 3, warning: Send uses a.*\nLine 3, warning: Send uses b/],
        ["DatatypeChannel(c, \"C\", event_mesage)", /event_mesage is not a sprite.*event_message/],
    ];
    for (const [line, expected] of cases) assert.match(await check(line), expected);
    const { text } = await call("check_diagram", { source: "Splitter(s)" });
    assert.match(text, /@startuml is missing/);
    assert.match(text, /not included/);
    assert.match(text, /@enduml is missing/);
});
