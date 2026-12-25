# EIP-PlantUML

EIP-PlantUML provides [Enterprise Integrations Patterns](https://www.enterpriseintegrationpatterns.com/) elements to [PlantUML](http://plantuml.com/) to provide easy support of designing EIP architectures for both, up-front design as well as development-time automated documentation generation.  

## Important Information 

Please bear in mind this repository is currently *Work in Progress* - therefore new features might be added regularly and breaking changes might be introduced more often than not. 


## Getting Started

You will need to download the `EIP-PlantUML.puml` file from the dist folder.  
This files includes everything you need to use the EIP patterns in your PlantUML diagramms.

At the top of your PlantUML model you need to include the `EIP-PlantUML.puml` file.

```c#
!include ../EIP-PlantUML/EIP-PlantUML.puml
```

If you want to include the most recent version of the `EIP-PlantUML.puml` file, you can alternatively use 

```c#
!includeurl https://raw.githubusercontent.com/plantuml-stdlib/EIP-PlantUML/main/dist/EIP-PlantUML.puml
```

to link to the latest version available in the master repository.

After including the `EIP-PlantUML.puml` file you can start using the EIP patterns as shown below. 

```c#
LAYOUT_LEFT_RIGHT()

MsgChannel(channel1, "Channel 1")
MsgChannel(channel2, "Channel 2")
Message(msg, "Message")

Send(channel1, msg)
Send(msg, channel2)
```
![Message Example](images/message_example.png)

## Visual Studio Code Snippets

The file [`snippets/eip-plantuml.code-snippets`](snippets/eip-plantuml.code-snippets) adds autocomplete for all EIP macros to Visual Studio Code. Type `eip` in a PlantUML file and pick a pattern, then use the Tab key to move between alias, label and any further arguments. If the list does not open by itself, press `Ctrl+Space`.

| Prefix | Inserts |
| ------ | ------- |
| `eip-start` | A new diagram that includes EIP-PlantUML |
| `eip-splitter`, `eip-msg-channel`, ... | The macro of a pattern, e.g. `Splitter(splitter, "Splitter")` |
| `eip-send`, `eip-pipe` | A connection between two elements |
| `eip-route`, `eip-route-condition` | An arrow with a message type, with or without a condition |
| `eip-next-to` | Two elements side by side, without an arrow |
| `eip-claim-check` | The claim check symbol, to be placed behind another pattern |
| `eip-hide-stereotypes`, `eip-layout-left-right` | The settings for the whole diagram |

To install the snippets:

1. Install a PlantUML extension that provides the `plantuml` language, for example [PlantUML by jebbs](https://marketplace.visualstudio.com/items?itemName=jebbs.plantuml).
2. Copy the file into the `.vscode` folder of your project. To use the snippets in all projects, run *Snippets: Configure Snippets* from the Command Palette, choose *New Global Snippets file* and paste the content.

## Supported Pattern 
The following pattern are currently supported:

### Message Construction

| Pattern | Macro | Image |
| ------- | ----- | ----- |
| Message | `Message(alias [,label])` | ![Message](sprites/message.png) |
| Command Message | `CommandMessage(alias [,label])` | ![Command Message](sprites/command_message.png) |
| Document Message | `DocumentMessage(alias [,label])` | ![Document Message](sprites/document_message.png) |
| Event Message | `EventMessage(alias [,label])` | ![Event Message](sprites/event_message.png) |
| Request-Reply | `RequestReply(alias [,label])` | ![Request-Reply](sprites/request_reply.png) |
| Return Address | `ReturnAddress(alias [,label])` | ![Return Address](sprites/return_address.png) |
| Correlation Identifier | `CorrelationIdentifier(alias [,label])` | ![Correlation Identifier](sprites/correlation_identifier.png) |
| Message Sequence | `MessageSequence(alias [,label])` | ![Message Sequence](sprites/message_sequence.png) |
| Message Expiration | `MessageExpiration(alias [,label])` | ![Message Expiration](sprites/message_expiration.png) |
| Format Indicator | NA | – |

### Message Routing

| Pattern | Macro | Image |
| ------- | ----- | ----- |
| Pipes and Filters | `Pipe(from, to)` | – |
| Pipes and Filters | `Filter(alias [,label])` | ![Pipes and Filters](sprites/filter.png) |
| Message Router | `MessageRouter(alias [,label])` | ![Message Router](sprites/message_router.png) |
| Content-Based Router | `ContentBasedRouter(alias [,label])` | ![Content-Based Router](sprites/content_based_router.png) |
| Message Filter | `MessageFilter(alias [,label])` | ![Message Filter](sprites/message_filter.png) |
| Dynamic Router | `DynamicRouter(alias [,label], dynamicrulebase)` | ![Dynamic Router](sprites/dynamic_router.png) |
| Recipient List | `RecipientList(alias [,label])` | ![Recipient List](sprites/recipient_list.png) |
| Splitter | `Splitter(alias [,label])` | ![Splitter](sprites/splitter.png) |
| Aggregator | `Aggregator(alias [,label])` | ![Aggregator](sprites/aggregator.png) |
| Resequencer | `Resequencer(alias [,label])` | ![Resequencer](sprites/resequencer.png) |
| Composed Message Processor | `ComposedMessageProcessor(alias [,label])` | ![Composed Message Processor](sprites/composed_message_processor.png) |
| Scatter-Gather | TBD | – |
| Routing Slip | `RoutingSlip(alias [,label])` | ![Routing Slip](sprites/routing_slip.png) |
| Process Manager | `ProcessManager(alias [,label])` | ![Process Manager](sprites/process_manager.png) |
| Message Broker | `MessageBroker(alias [,label])` | ![Message Broker](sprites/message_broker.png) |

### Message Transformation

| Pattern | Macro | Image |
| ------- | ----- | ----- |
| Message Translator | `MessageTranslator(alias [,label])` | ![Message Translator](sprites/message_translator.png) |
| Envelope Wrapper | `Wrapper(alias [,label])` | ![Envelope Wrapper](sprites/wrapper.png) |
| Envelope Wrapper | `Unwrapper(alias [,label])` | ![Envelope Wrapper](sprites/unwrapper.png) |
| Data Enricher (also Content Enricher) | `DataEnricher(alias [,label], datasource)` | ![Data Enricher (also Content Enricher)](sprites/data_enricher.png) |
| Content Filter | `ContentFilter(alias [,label])` | ![Content Filter](sprites/content_filter.png) |
| Claim Check | `Item(alias) <<$claim_check>>` | ![Claim Check](sprites/claim_check.png) |
| Claim Check | `Item(alias, "<$claim_check>")` | ![Claim Check](sprites/claim_check.png) |
| Claim Check | `Item(alias, "label <$claim_check>")` | ![Claim Check](sprites/claim_check.png) |
| Normalizer | `Normalizer(alias [,label])` | ![Normalizer](sprites/normalizer.png) |
| Canonical Data Model | TBD | – |

### Messaging Endpoints

| Pattern | Macro | Image |
| ------- | ----- | ----- |
| Message Endpoint | `MessageEndpoint(alias [,label])` | ![Message Endpoint](sprites/message_endpoint.png) |
| Messaging Gateway | `MessagingGateway(alias [,label])` | ![Messaging Gateway](sprites/messaging_gateway.png) |
| Messaging Mapper | `MessagingMapper(alias [,label])` | ![Messaging Mapper](sprites/messaging_mapper.png) |
| Transactional Client | `TransactionalProducer(alias [,label])` | ![Transactional Client](sprites/transactional_producer.png) |
| Transactional Client | `TransactionalConsumer(alias [,label])` | ![Transactional Client](sprites/transactional_consumer.png) |
| Polling Consumer | `PollingConsumer(alias [,label])` | ![Polling Consumer](sprites/polling_consumer.png) |
| Event-Driven Consumer | `EventDrivenConsumer(alias [,label])` | ![Event-Driven Consumer](sprites/eventdriven_consumer.png) |
| Competing Consumers | `CompetingConsumers(alias [,label])` | ![Competing Consumers](sprites/competing_consumers.png) |
| Message Dispatcher | `MessageDispatcher(alias [,label])` | ![Message Dispatcher](sprites/message_dispatcher.png) |
| Selective Consumer (Message Selector) | `SelectiveConsumer(alias [,label])` | ![Selective Consumer (Message Selector)](sprites/selective_consumer.png) |
| Durable Subscription | `DurableSubscriber(alias [,label])` | ![Durable Subscription](sprites/durable_subscriber.png) |
| Durable Subscription | `NonDurableSubscriber(alias [,label])` | ![Durable Subscription](sprites/nondurable_subscriber.png) |
| Idempotent Receiver | TBD | – |
| Service Activator | `ServiceActivator(alias [,label])` | ![Service Activator](sprites/service_activator.png) |

### Messaging Channels

| Pattern | Macro | Image |
| ------- | ----- | ----- |
| Messaging Channel | `MsgChannel(alias [,label])` | ![Messaging Channel](sprites/queue.png) |
| Point-to-Point Channel | `P2PChannel(alias [,label] )` | ![Point-to-Point Channel](sprites/p2p_channel.png) |
| Publish-Subscribe Channel | `PubSubChannel(alias [,label])` | ![Publish-Subscribe Channel](sprites/pubsub_channel.png) |
| Datatype Channel | `DatatypeChannel(alias [,label [,type]])` | ![Datatype Channel](sprites/datatype_channel.png) |
| Invalid Message Channel | `InvalidMsgChannel(alias [,label])` | ![Invalid Message Channel](sprites/invalid_message_channel.png) |
| Dead Letter Channel | `DeadLetterChannel(alias [,label])` | ![Dead Letter Channel](sprites/dead_letter_queue.png) |
| Guaranteed Delivery | `GuaranteedDelivery(alias [,label])` | ![Guaranteed Delivery](sprites/guaranteed_delivery.png) |
| Channel Adapter | `ChannelAdapter(alias [,label])` | ![Channel Adapter](sprites/channel_adapter.png) |
| Channel Adapter, application on the left | `ChannelAdapterLeft(alias [,label])` | ![Channel Adapter, application on the left](sprites/channel_adapter_left.png) |
| Channel Adapter, application on the right | `ChannelAdapterRight(alias [,label])` | ![Channel Adapter, application on the right](sprites/channel_adapter_right.png) |
| Messaging Bridge | `MsgBridge(alias [,label])` | ![Messaging Bridge](sprites/bridge.png) |
| Message Bus | `MsgBus(alias [,label])` | ![Message Bus](sprites/message_bus.png) |
| Message Bus, resizable | `MsgBusHorizontal(alias [,label [,width]])` | [Example](#message-bus) |
| Message Bus, resizable | `MsgBusVertical(alias [,label [,lines]])` | [Example](#message-bus) |

### System Management

| Pattern | Macro | Image |
| ------- | ----- | ----- |
| Control Bus | `ControlBus(alias)` | ![Control Bus](sprites/control_bus.png) |
| Detour | `Detour(alias [,label])` | ![Detour](sprites/detour.png) |
| Wire Tap | `WireTap(alias [,label])` | ![Wire Tap](sprites/wire_tap.png) |
| Message History | `MessageHistory(alias [,label], history)` | ![Message History](sprites/message.png) |
| Message Store | `MessageStore(alias [,label])` | ![Message Store](sprites/message_store.png) |
| Smart Proxy | `SmartProxy(alias [,label])` | ![Smart Proxy](sprites/smart_proxy.png) |
| Test Message | `TestMessage(alias [,label])` | ![Test Message](sprites/test_message.png) |
| Channel Purger | `ChannelPurger(alias [,label])` | ![Channel Purger](sprites/channel_purger.png) |

## Examples 

### Dynamic Message Router 
The dynamic message router is one of the more complex patterns. To apply this stencil, you must defne the dynamic rule base to be used for this router. 

The following exmaple

```csharp
rectangle "Dynamic Rulebase" as rulebase
DynamicRouter(dynamicrouter, "My Dynamic Router", rulebase)

Message(msg, "My Message")
Send(msg, dynamicrouter)

MsgChannel(queue1, "My Destination 1")
Send(dynamicrouter, queue1)

MsgChannel(queue2, "My Destination 2")
Send(dynamicrouter, queue2)
```
results in the graphic below:

![Dynamic Message Router Example](images/dynamicrouter_example.png)

### Content-Based Router

Use `Route(from, to, type [, condition])` to show which message a router sends where. The type is the name of a sprite, for example `event_message`, `document_message` or `command_message`:

```csharp
HIDE_STEREOTYPES()

Message(incoming, "Incoming")
ContentBasedRouter(router, "Router")
MsgChannel(events, "Events")
MsgChannel(documents, "Documents")
MsgChannel(commands, "Commands")

Send(incoming, router)
Route(router, events, event_message)
Route(router, documents, document_message, "amount > 100")
Route(router, commands, command_message)
```

![Content-Based Router Example](images/content_based_router_example.png)

`Route` works between all elements, for example with a Message Router, Recipient List or Message Filter. PlantUML does not check whether the type matches the target.

### Datatype Channel

A Datatype Channel carries only one type of message. To show which one, add the name of a sprite as third argument, for example `event_message`, `document_message` or `command_message`:

```csharp
EventMessage(event, "Price changed")
DatatypeChannel(events, "Events", event_message)
Send(event, events)

DocumentMessage(document, "Invoice")
DatatypeChannel(documents, "Documents", document_message)
Send(document, documents)
```

![Datatype Channel Example](images/datatype_channel_example.png)

You can use every [sprite of this library](sprites/README.md) or your own. PlantUML does not check whether the messages match the type.

### Message Bus

`MsgBusHorizontal` and `MsgBusVertical` draw a message bus in the size you need. Use the horizontal bus with the default layout and give its width in pixels:

```csharp
skinparam linetype ortho

rectangle "Web Shop" as shop
rectangle "Billing" as billing
rectangle "Warehouse" as warehouse
rectangle "Shipping" as shipping
MsgBusHorizontal(bus, "Message Bus", 350)

shop <--> bus
billing <--> bus
bus <--> warehouse
bus <--> shipping
```

![Message Bus Example](images/message_bus_example.png)

Use `MsgBusVertical(bus, "Message Bus", 5)` with `LAYOUT_LEFT_RIGHT()`. The number stands for the empty lines above and below the label.

* `skinparam linetype ortho` gives each system its own straight arrow. It changes all arrows of the diagram.
* The width needs a recent PlantUML version, it was tested with 1.2022.14 and later.
* The diagram needs at least one other element, otherwise PlantUML reads it as a sequence diagram.

### Message History

A Message History lists the stations a message has passed through. The history is always the last argument, `\n` separates the stations:

```csharp
Message(order, "Order")
Splitter(splitter, "Splitter")
MessageHistory(item, "Order Item", "1. Splitter")
MessageTranslator(translator, "Translator")
MessageHistory(translated, "Order Item", "1. Splitter\n2. Translator")

Send(order, splitter)
Send(splitter, item)
Send(item, translator)
Send(translator, translated)
```

![Message History Example](images/message_history_example.png)

### Elements Side by Side

Use `NextTo(first, second)` to place two elements next to each other without a visible arrow, for example the messages that leave a splitter:

```csharp
HIDE_STEREOTYPES()

Message(newOrder, "New order")
Splitter(splitter, "Splitter")
Message(item1, "Item 1")
Message(item2, "Item 2")
Message(item3, "Item 3")

Send(newOrder, splitter)
Send(splitter, item1)
NextTo(item1, item2)
NextTo(item2, item3)
```

![Elements Side by Side Example](images/next_to_example.png)

With `LAYOUT_LEFT_RIGHT()` the elements are placed below each other instead.

### Claim Check 

The Claim Check pattern can be applied to other patterns. There are several ways, this can done using the EIP-PlantUML as shown by the following example. It can be either used as alternative sterotype, as iconic label or as a label combined with a label text.

```csharp
ContentFilter(filter1) <<$claim_check>>

ContentFilter(filter2, "<$claim_check>")

ContentFilter(filter3, "secure filter <$claim_check>")
```

![Claim Check Example](images/claim_check.png)

### Messaging Mapper 

The Messaging Mapper transforms domain objects into messages required by the messaging mapper and vice versa. 

Therefore, EAI-PlantUML introduces the following metapher for the Messaging Mapper.

![Messaging Mapper Metapher](images/messaging_mapper.png)

The original example introduced by G. Hoppe then can be written like
```csharp
rectangle "Business Object" as obj
component [Messaging\nInfrastructure] as infra
MessagingMapper(mapper, "Messaging Mapper") 
obj -- mapper
Send(mapper, infra)
```

![Messaging Mapper Example](images/messaging_mapper_example.png)

### Control Bus 

A Control Bus is used to manage an enterprise integration system. It uses the same messaging mechanism used by the application data, but uses separate channels to transmit data that is relevant to the management of components involved in the message flow.

The following example shows how to create the ![original Control Bus example](https://www.enterpriseintegrationpatterns.com/patterns/messaging/ControlBus.html)  easily with PlantUML while connecting each system using the `<-->` command.

```csharp
rectangle System1
rectangle System2
rectangle System3 

Message(source) 
Message(target) 

ControlBus("cb") 

Send(source, System1) 
Send(System1, System2) 
Send(System2, System3) 
Send(System3, target) 

System1 <--> cb 
System2 <--> cb 
System3 <--> cb 
```

![Contol Bus Example](images/control_bus_example.png)

## Additional Features 

## Stereotypes
While stereotypes are great for new users and small examples, documentation frequently used often does not need this additional metadata. Therefore, stereotypes can be swithed off for the overall diagramm using `HIDE_STEREOTYPES()`.

The following example shows an example with hidden sterotypes. 

```csharp 
HIDE_STEREOTYPES()

Message(src, "source")
MsgChannel(queue, "queue")
Message(dest, "destination")
Send(src, queue)
Send(queue, dest)
````
![Diagram without stereotypes ](images/hide_stereotypes.png)

## Horizontal Layout 
In some cases it is required to use a horizontal layout.
You can force this layout by calling 

```csharp
LAYOUT_LEFT_RIGHT()
```

## Tests

Tests and scripts are located in the `test`folder of this project.

### Pattern Tests: test_patterns.py

Renders every pattern from the `dist` file and checks its stereotype, label, sprite and links. It also checks that the `dist` file, the sprites and this README are up to date.

The tests need Python 3, Java and a `plantuml.jar` in the `scripts` folder (or its path in `PLANTUML_JAR`). Graphviz is not required. Without the jar, the rendering tests are skipped.

```bash
python3 test/test_patterns.py            # all tests
python3 test/test_patterns.py -k label   # only tests with "label" in their name
```

### Test Script: testlabel.sh 

In issue #29 there was an issue reported where `_labels` have been not rendered. This ussue was reported on Windows 10 using PLantUML v1.2019.8. To avoid this, in the definition string, the label declaration has to be precendet by a space. This test script verifies this requirement. The script return `0`if the test is passend, `1`otherwise. 

```bash
 FAILED: Issues detected
420:!define ChannelAdapterLeft(_alias, _label) rectangle "<$channel_adapter_left>\r_label" as _alias <<channel adapter left>> 
422:!define ChannelAdapterRight(_alias, _label) rectangle "<$channel_adapter_right>\r_label" as _alias <<channel adapter right>> 
AndreassMacBook:test andreas$ ./testlabel.sh 
 PASSED: No issues detected.
 ```

## Background
Enterprise Intergartion Patterns are a set of 65 patterns, mainly based on messaging concepts introduced Gregor Hohpe and Bobby Woolf. The Website [Enterprise Integration Patterns](https://www.enterpriseintegrationpatterns.com/) provides an extensive overview of these patterns. 

These patterns come in handy when dealing with large scale enterprise architectures especially based on messaging systems. 

While documenting large systems with manual tools like Microsoft Visio takes an enourmous amount of time, [PlantUML](http://plantuml.com/) provides an elegant way of coding such architecures top-down or creating documentation based on your source codes. 

There fore the EIP patterns is designed to support this bottom up documentation. The EIP patterns also play well with the [C4-PlantUML](https://github.com/RicardoNiepel/C4-PlantUML) extension by Ricardo Niepel when it comes to Level 4 of the C4 model. 

The [C4 Model](http://c4model.com/) is a elegant way introduced by Simon Brow for describing and communicating software architectures up-front. 

## Icon Credits

The sprites `p2p_channel`, `pubsub_channel`, `datatype_channel`, `message_broker`, `filter`, `channel_adapter`, `content_based_router`, `dynamic_router`, `durable_subscriber`, `nondurable_subscriber`, `selective_consumer`, `polling_consumer`, `competing_consumers` and `guaranteed_delivery` are redrawn and simplified from the pattern icons of [enterpriseintegrationpatterns.com](https://www.enterpriseintegrationpatterns.com/) by Gregor Hohpe and Bobby Woolf, which are available under the [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) license.

## Feedback

[@aheil](https://twitter.com/aheil)\
[#eipplantuml](https://twitter.com/hashtag/eipplantuml?src=hash)

## Contribution

If interested in contributing to this project, please make sure to read the [Contribution Guidelines](https://github.com/aheil/EIP-PlantUML/blob/master/CONTRIBUTING.md) first. 

## Further References
* [AWS-PlantUML](https://github.com/milo-minderbinder/AWS-PlantUML)
* [Office Icons for PlantUML](https://github.com/Roemer/plantuml-office)
* [Azure-PlantUML](https://github.com/RicardoNiepel/Azure-PlantUML)
