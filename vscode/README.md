# EIP PlantUML Snippets

Draw [Enterprise Integration Patterns](https://www.enterpriseintegrationpatterns.com/) with PlantUML. Type `eip` in a PlantUML file, pick a pattern, and use the Tab key to move between its fields.

![Content-based router drawn with EIP-PlantUML](https://raw.githubusercontent.com/plantuml-stdlib/EIP-PlantUML/v1.1.0/images/content_based_router_example.png)

## Requirements

- Visual Studio Code 1.101 or newer
- An extension that adds PlantUML support, for example [PlantUML by jebbs](https://marketplace.visualstudio.com/items?itemName=jebbs.plantuml). It provides the `plantuml` language and the preview.

## Getting Started

1. Create a file that ends with `.puml`.
2. Type `eip-start` to insert an empty diagram that includes [EIP-PlantUML](https://github.com/plantuml-stdlib/EIP-PlantUML).
3. Type `eip` to see all patterns. If the list does not open by itself, press `Ctrl+Space`.

| Prefix | Inserts |
| ------ | ------- |
| `eip-start` | A new diagram that includes EIP-PlantUML |
| `eip-splitter`, `eip-msg-channel`, ... | The macro of a pattern, e.g. `Splitter(splitter, "Splitter")` |
| `eip-send`, `eip-pipe` | A connection between two elements |
| `eip-route`, `eip-route-condition` | An arrow with a message type, with or without a condition |
| `eip-next-to` | Two elements side by side, without an arrow |
| `eip-claim-check` | The claim check symbol, to be placed behind another pattern |
| `eip-hide-stereotypes`, `eip-layout-left-right` | The settings for the whole diagram |

The inserted diagram loads EIP-PlantUML from GitHub, so rendering it needs an internet connection.

## Diagrams with an AI assistant

The extension brings an MCP server, so an AI assistant can use the patterns without guessing the macros. Once it is active, ask for a diagram, for example: *Draw an order process with a splitter, a router and two queues with EIP-PlantUML.*

![Order process with a splitter, a router and two queues](https://raw.githubusercontent.com/plantuml-stdlib/EIP-PlantUML/main/images/order_process_example.png)

| Tool | Does |
| ---- | ---- |
| `list_patterns` | Lists all patterns, or those that match a search |
| `get_pattern` | Shows the macro of a pattern with an example |
| `check_diagram` | Finds unknown macros, wrong arguments and undeclared elements |

The server runs on your computer. It does not read files and makes no network requests, it only sees what the assistant passes to it.

### GitHub Copilot in Visual Studio Code

The server is installed together with this extension. To activate it:

1. Open the Command Palette and run *MCP: List Servers*.
2. Choose *EIP PlantUML*, then *Start Server*.
3. Open the chat in *Agent* mode. *EIP PlantUML* appears under the tools of the chat, where you can also switch it off.

### Claude Code

Claude Code needs its own entry for the server, and [Node.js](https://nodejs.org/) 22 or newer to run it.

1. Install this extension, it contains the server.
2. Add the server for all your projects. On Windows, replace `~` or `${HOME}` with the path of your user folder:

   ```bash
   claude mcp add --scope user eip-plantuml -- node ~/.vscode/extensions/aheil.eip-plantuml-snippets-1.2.0/dist/server.js
   ```

   If you do not have the `claude` command, create a file `.mcp.json` in the folder of your project instead:

   ```json
   {
     "mcpServers": {
       "eip-plantuml": {
         "command": "node",
         "args": ["${HOME}/.vscode/extensions/aheil.eip-plantuml-snippets-1.2.0/dist/server.js"]
       }
     }
   }
   ```

3. Start a new session, and approve the server if Claude Code asks for it. Type `/mcp` to see whether it is connected.

The path contains the version of the extension. After an update, run `claude mcp remove --scope user eip-plantuml` and add the server again with the new version, or change the path in `.mcp.json`.

## More

- [All patterns with their images](https://github.com/plantuml-stdlib/EIP-PlantUML#supported-pattern)
- [Report a problem](https://github.com/plantuml-stdlib/EIP-PlantUML/issues)
