import data from "../data/catalog.json";

export const { include, sprites, macros } = data;

const byMacro = new Map(macros.map((entry) => [entry.macro, entry]));

export const find = (macro) => byMacro.get(macro);

const simplify = (text) => text.toLowerCase().replace(/^eip[-_ ]/, "").replace(/[^a-z0-9]/g, "");

export function signatures(entry) {
    return entry.variants.map((params) => `${entry.macro}(${params.join(", ")})`);
}

/** All macros whose name, pattern or category contains the text. */
export function search(text = "") {
    const wanted = simplify(text);
    return macros.filter((entry) =>
        [entry.macro, entry.pattern, entry.category].some((name) => simplify(name).includes(wanted)));
}

/** The macros of one pattern: "Dynamic Router", "DynamicRouter" and "eip-dynamic-router" all work. */
export function lookup(name) {
    const wanted = simplify(name);
    const exact = macros.filter((entry) =>
        simplify(entry.macro) === wanted || simplify(entry.pattern) === wanted);
    return exact.length || !wanted ? exact : search(name);
}

function distance(a, b) {
    let row = Array.from({ length: b.length + 1 }, (_, i) => i);
    for (let i = 1; i <= a.length; i++) {
        const next = [i];
        for (let j = 1; j <= b.length; j++) {
            next[j] = Math.min(next[j - 1] + 1, row[j] + 1, row[j - 1] + (a[i - 1] !== b[j - 1]));
        }
        row = next;
    }
    return row[b.length];
}

/** Up to three names that are close to the given one. */
export function similar(name, candidates) {
    const wanted = simplify(name);
    return candidates
        .map((candidate) => {
            const other = simplify(candidate);
            const partial = wanted.length > 3 && (other.includes(wanted) || wanted.includes(other));
            return [partial ? 1 : distance(wanted, other), candidate];
        })
        .filter(([steps]) => steps <= Math.max(2, wanted.length / 3))
        .sort(([a], [b]) => a - b)
        .slice(0, 3)
        .map(([, candidate]) => candidate);
}
