import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";
import { version } from "../package.json";
import { include, lookup, macros, search, signatures, similar } from "./catalog.js";
import { check } from "./check.js";

const INSTRUCTIONS = `Draws Enterprise Integration Patterns with PlantUML and the library EIP-PlantUML.
Look up the macros with list_patterns or get_pattern instead of guessing them. Start diagrams with

@startuml
!include ${include}

Connect elements with Send(from, to) or Route(from, to, type). LAYOUT_LEFT_RIGHT() draws them from left to right.
Queues, databases and other elements of PlantUML can be mixed with the patterns.
For a claim check put <<$claim_check>> behind a pattern, e.g. ContentFilter(filter) <<$claim_check>>.
Run check_diagram on the result and fix what it reports before you show it.`;

const text = (value) => ({ content: [{ type: "text", text: value }] });
const readOnly = { readOnlyHint: true, openWorldHint: false };

function list(entries) {
    const categories = Map.groupBy(entries, (entry) => entry.category);
    return [...categories].map(([category, items]) =>
        [`## ${category}`, ...items.map((entry) => `- ${entry.pattern}: ${signatures(entry).join(" or ")}`)].join("\n"),
    ).join("\n\n");
}

function describe(entry) {
    return [`## ${entry.macro}`,
        `Pattern: ${entry.pattern} (${entry.category})`,
        `Use: ${signatures(entry).join(" or ")}`,
        `Example: ${entry.example}`,
        ...(entry.link ? [`More: ${entry.link}`] : [])].join("\n");
}

function createServer() {
    const server = new McpServer({ name: "eip-plantuml", version }, { instructions: INSTRUCTIONS });

    server.registerTool("list_patterns", {
        title: "List EIP patterns",
        description: "Lists the Enterprise Integration Patterns and helpers that EIP-PlantUML can draw, with their macros.",
        inputSchema: z.object({
            search: z.string().max(100).optional()
                .describe("Part of a pattern name or category, e.g. router or Messaging Channels"),
        }),
        annotations: readOnly,
    }, async ({ search: wanted }) => {
        const found = search(wanted);
        return text(found.length ? list(found) : `Nothing matches "${wanted}". Call list_patterns without search to see everything.`);
    });

    server.registerTool("get_pattern", {
        title: "Describe an EIP pattern",
        description: "Shows the PlantUML macro of a pattern with its arguments, an example and a link to the description of the pattern.",
        inputSchema: z.object({
            name: z.string().min(1).max(100).describe("A pattern or macro, e.g. Dynamic Router or MsgChannel"),
        }),
        annotations: readOnly,
    }, async ({ name }) => {
        const found = lookup(name);
        if (found.length) return text(found.map(describe).join("\n\n"));
        const names = similar(name, macros.map((entry) => entry.macro));
        return {
            ...text(`EIP-PlantUML has no pattern "${name}".${names.length ? ` Similar: ${names.join(", ")}.` : ""}`),
            isError: true,
        };
    });

    server.registerTool("check_diagram", {
        title: "Check an EIP diagram",
        description: "Checks PlantUML source for mistakes in the use of EIP-PlantUML: unknown macros, wrong arguments, undeclared elements, a missing include. Does not render the diagram.",
        inputSchema: z.object({
            source: z.string().max(200_000).describe("The whole diagram, from @startuml to @enduml"),
        }),
        annotations: readOnly,
    }, async ({ source }) => {
        const problems = check(source);
        return text(problems.length
            ? problems.map(({ line, severity, message }) => `Line ${line}, ${severity}: ${message}`).join("\n")
            : "No problems found. The diagram was not rendered.");
    });

    return server;
}

serveStdio(createServer);
