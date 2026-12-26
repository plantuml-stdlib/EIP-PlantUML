# EIP PlantUML Snippets

Draw [Enterprise Integration Patterns](https://www.enterpriseintegrationpatterns.com/) with PlantUML. Type `eip` in a PlantUML file, pick a pattern, and use the Tab key to move between its fields.

![Content-based router drawn with EIP-PlantUML](https://raw.githubusercontent.com/plantuml-stdlib/EIP-PlantUML/v1.1.0/images/content_based_router_example.png)

## Requirements

You need an extension that adds PlantUML support to Visual Studio Code, for example [PlantUML by jebbs](https://marketplace.visualstudio.com/items?itemName=jebbs.plantuml). It provides the `plantuml` language and the preview.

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

## Diagrams with the chat

The extension brings an MCP server, so an agent in the chat can use the patterns without guessing the macros. Ask for example: *Draw an order process with a splitter, a router and two queues with EIP-PlantUML.* The server appears as *EIP PlantUML* under the tools of the chat, where you can switch it off.

| Tool | Does |
| ---- | ---- |
| `list_patterns` | Lists all patterns, or those that match a search |
| `get_pattern` | Shows the macro of a pattern with an example |
| `check_diagram` | Finds unknown macros, wrong arguments and undeclared elements |

The server runs on your computer. It does not read files and makes no network requests, it only sees what the chat passes to it.

## More

- [All patterns with their images](https://github.com/plantuml-stdlib/EIP-PlantUML#supported-pattern)
- [Report a problem](https://github.com/plantuml-stdlib/EIP-PlantUML/issues)
