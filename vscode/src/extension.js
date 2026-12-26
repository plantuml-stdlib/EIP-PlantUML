import * as vscode from "vscode";

/** Offers the MCP server to the chat of Visual Studio Code. The snippets work without this. */
export function activate(context) {
    const server = vscode.Uri.joinPath(context.extensionUri, "dist", "server.js").fsPath;
    context.subscriptions.push(vscode.lm.registerMcpServerDefinitionProvider("eip-plantuml", {
        provideMcpServerDefinitions: () => [
            // Runs with the Node.js of Visual Studio Code, so users do not have to install it.
            new vscode.McpStdioServerDefinition("EIP PlantUML", process.execPath, [server],
                { ELECTRON_RUN_AS_NODE: "1" }, context.extension.packageJSON.version),
        ],
    }));
}
