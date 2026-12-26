// Bundles the extension and its MCP server into dist/, so the package needs no node_modules.
import { existsSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { build } from "esbuild";

rmSync("dist", { recursive: true, force: true });
const { metafile } = await build({
    entryPoints: ["src/extension.js", "src/server.js"],
    outdir: "dist",
    bundle: true,
    minify: true,
    platform: "node",
    target: "node22",
    format: "cjs",
    external: ["vscode"],
    metafile: true,
});

// The licenses of the bundled packages have to be shipped with them.
const packages = new Set(Object.values(metafile.outputs)
    .flatMap((output) => Object.entries(output.inputs))
    .filter(([, { bytesInOutput }]) => bytesInOutput > 0)
    .map(([path]) => path.match(/^node_modules\/(?:@[^/]+\/)?[^/]+/)?.[0])
    .filter(Boolean));
const notices = [...packages].sort().map((path) => {
    const { name, version, license } = JSON.parse(readFileSync(`${path}/package.json`, "utf8"));
    const file = existsSync(path) && readdirSync(path).find((entry) => /^licen[sc]e/i.test(entry));
    if (!file) throw new Error(`${name} has no license file`);
    return `${name} ${version} (${license})\n\n${readFileSync(`${path}/${file}`, "utf8").trim()}\n`;
});
writeFileSync("dist/THIRD_PARTY_LICENSES.txt", notices.join(`\n${"-".repeat(70)}\n\n`));
console.log(`dist/ written, with ${packages.size} bundled packages`);
