import { find, include, macros, signatures, similar, sprites } from "./catalog.js";

const CALL = /^\s*([A-Za-z_]\w*)\s*\(/;
const DEFINITION = /^\s*!(?:unquoted\s+|final\s+)*(?:definelong|define|procedure|function)\s+(\$?\w+)/;
const INCLUDE = /^\s*!include\w*\s+(.+)/;
const ELEMENT = /^\s*(?:actor|agent|artifact|boundary|card|cloud|collections|component|control|database|entity|file|folder|frame|hexagon|interface|node|package|person|process|queue|rectangle|stack|storage|usecase)\s+(\w+)/;

// Parameters that are names of elements and parameters that refer to other elements.
const NAMES = new Set(["alias", "from", "to", "first", "second", "rulebase", "datasource"]);
const REFERENCES = new Set([...NAMES].filter((name) => name !== "alias"));

/** The arguments of the call whose bracket opens at `start`, or null if it is not closed. */
function splitArguments(line, start) {
    const args = [];
    let depth = 0, quoted = false, current = "";
    for (const char of line.slice(start)) {
        if (char === '"') quoted = !quoted;
        if (!quoted && char === "(" && depth++ === 0) continue;
        if (!quoted && char === ")" && --depth === 0) {
            return args.length || current.trim() ? [...args, current.trim()] : [];
        }
        if (!quoted && char === "," && depth === 1) {
            args.push(current.trim());
            current = "";
        } else {
            current += char;
        }
    }
    return null;
}

/** The lines of the diagram without comments, which keep their numbers. */
function code(source) {
    return source
        .replace(/\/'[\s\S]*?'\//g, (comment) => comment.replace(/[^\n]/g, ""))
        .split(/\r?\n/)
        .map((line) => (/^\s*'/.test(line) ? "" : line));
}

/** Finds mistakes in the use of EIP-PlantUML. It does not replace a run of PlantUML. */
export function check(source) {
    const problems = [];
    const report = (line, severity, message) => problems.push({ line, severity, message });
    const lines = code(source);

    const own = new Set(), declared = new Set(), ownSprites = new Set();
    let library = false, otherIncludes = false;
    for (const line of lines) {
        const included = line.match(INCLUDE)?.[1];
        if (included) {
            if (/EIP[-_]PlantUML/i.test(included)) library = true;
            else otherIncludes = true;
        }
        const definition = line.match(DEFINITION);
        if (definition) own.add(definition[1]);
        const element = line.match(ELEMENT);
        if (element) declared.add(element[1]);
        for (const [, name] of line.matchAll(/\bas\s+(\w+)/g)) declared.add(name);
        const sprite = line.match(/^\s*sprite\s+\$?(\w+)/);
        if (sprite) ownSprites.add(sprite[1]);
    }
    if (!lines.some((line) => /^\s*@startuml\b/.test(line))) report(1, "error", "@startuml is missing");
    if (!lines.some((line) => /^\s*@enduml\b/.test(line))) report(lines.length, "error", "@enduml is missing");
    if (!library) report(1, "error", `The library is not included, add: !include ${include}`);

    const references = [];
    lines.forEach((line, index) => {
        const number = index + 1;
        const match = line.match(CALL);
        if (!match || own.has(match[1])) return;
        const macro = match[1];
        const entry = find(macro);
        const args = splitArguments(line, match[0].length - 1);
        if (!entry) {
            if (args?.[0]) declared.add(args[0]); // may be an element of another library
            const names = similar(macro, macros.map((item) => item.macro));
            const hint = names.length ? `, did you mean ${names.join(" or ")}?` : "";
            report(number, otherIncludes ? "warning" : "error",
                `${macro} is not a macro of EIP-PlantUML${hint}`);
            return;
        }
        if (!args) {
            report(number, "error", `The closing bracket or quote of ${macro} is missing`);
            return;
        }
        const params = entry.variants.find((variant) => variant.length === args.length);
        if (!params) {
            if (args[0]) declared.add(args[0]);
            report(number, "error",
                `${macro} does not take ${args.length} argument(s), use ${signatures(entry).join(" or ")}`);
            return;
        }
        params.forEach((param, position) => {
            const value = args[position];
            if (value.startsWith("$")) return; // a variable of the preprocessor
            if (NAMES.has(param) && !/^\w+$/.test(value)) {
                report(number, "error", `The argument ${param} of ${macro} must be a plain name, not ${value || "empty"}`);
            } else if (param === "alias") {
                declared.add(value);
            } else if (REFERENCES.has(param)) {
                references.push([number, macro, value]);
            } else if (param === "type" && !sprites.includes(value) && !ownSprites.has(value)) {
                const names = similar(value, sprites);
                report(number, "error", `${value} is not a sprite of EIP-PlantUML`
                    + (names.length ? `, did you mean ${names.join(" or ")}?` : ""));
            }
        });
    });
    for (const [number, macro, name] of references) {
        if (!declared.has(name)) {
            report(number, "warning", `${macro} uses ${name}, but no element has this name`);
        }
    }
    return problems.sort((a, b) => a.line - b.line);
}
