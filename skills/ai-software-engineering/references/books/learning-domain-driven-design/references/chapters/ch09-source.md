# Communication Patterns

<!-- PDF_PAGE: 258 -->

# PDF p. 258

## Chapter 9. Communication Patterns

Chapters 5-8 presented tactical design patterns that define the different ways to implement a system's components: how to model the business logic and how to organize the internals of a bounded context architecturally. In this chapter, we will step beyond the boundaries of a single component and discuss the patterns for organizing the flow of communication across a system's elements. The patterns you will learn about in this chapter facilitate cross-bounded context communication, address the limitations imposed by aggregate design principles, and orchestrate business processes spanning multiple system components.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 259 -->

# PDF p. 259

Model Translation
A bounded context is the boundary of a model—a ubiquitous language. As
you learned in Chapter 3, there are different patterns for designing
communication across different bounded contexts. Suppose the teams
implementing two bounded contexts are communicating effectively and
willing to collaborate. In this case, the bounded contexts can be integrated
in a partnership: the protocols can be coordinated in an ad hoc manner, and
any integration issues can be effectively addressed through communication
between the teams. Another cooperation-driven integration method is
shared kernel: the teams extract and co-evolve a limited portion of a model;
for example, extracting the bounded contexts’ integration contracts into a
co-owned repository.
In a customer–supplier relationship, the balance of power tips toward either
the upstream (supplier) or the downstream (consumer) bounded context.
Suppose the downstream bounded context cannot conform to the upstream
bounded context’s model. In this case, a more elaborate technical solution is
required that can facilitate communication by translating the bounded
contexts’ models.
This translation can be handled by one, or sometimes both, sides: the
downstream bounded context can adapt the upstream bounded context’s
model to its needs using an anticorruption layer (ACL), while the upstream
bounded context can act as an open-host service (OHS) and protect its
consumers from changes to its implementation model by using an
integration-specific published language. Since the translation logic is
similar for both the anticorruption layer and the open-host service, this
chapter covers the implementation options without differentiating between
the patterns and mentions the differences only in exceptional cases.
The model’s translation logic can be either stateless or stateful. Stateless
translation happens on the fly, as incoming (OHS) or outgoing (ACL)
requests are issued, while stateful translation involves a more complicated

<!-- PDF_PAGE: 260 -->

# PDF p. 260

translation logic that requires a database. Let’s see design patterns for
implementing both types of model translation.

                              OceanofPDF.com

<!-- PDF_PAGE: 261 -->

# PDF p. 261

## Stateless Model Translation

For stateless model translation, the bounded context that owns the translation (OHS for upstream, ACL for downstream) implements the proxy design pattern to interject the incoming and outgoing requests and map the source model to the bounded context's target model. This is depicted in Figure 9-1.



Implementation of the proxy depends on whether the bounded contexts are communicating synchronously or asynchronously.

## Synchronous

The typical way to translate models used in synchronous communication is to embed the transformation logic in the bounded context's codebase, as shown in Figure 9-2. In an open-host service, translation to the public language takes place when processing incoming requests, and in an anticorruption layer, it occurs when calling the upstream bounded context.



Figure 9-2. Synchronous communication

In some cases, it can be more cost-effective and convenient to offload the translation logic to an external component such as an API gateway pattern. The API gateway component can be an open source software-based solution such as Kong or KrakenD, or it can be a cloud vendor's managed service such as AWS API Gateway, Google Apigee, or Azure API Management.

### Visual source notes

A proxy translates the source model of the request into the target model.

The synchronous proxy transforms both the outgoing request and the incoming response.

[Original PDF p. 261 — asset-p0261-01 no Drive](https://drive.google.com/file/d/1uhWvRONm87FguQ80nX0XmbOJSZIBHJWs/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0261-01.png` · [Original PDF p. 261 — asset-p0261-02 no Drive](https://drive.google.com/file/d/1OWZcnBTLrLnnbwCs6x8JUTDaEQUmbI63/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0261-02.png`

<!-- PDF_PAGE: 262 -->

# PDF p. 262

For bounded contexts implementing the open-host pattern, the API gateway is responsible for converting the internal model into the integrationoptimized published language. Moreover, having an explicit API gateway can alleviate the process of managing and serving multiple versions of the bounded context's API, as depicted in Figure 9-3.

Figure 9-3. Exposing different versions of the published language



Anticorruption layers implemented using an API gateway can be consumed by multiple downstream bounded contexts. In such cases, the anticorruption layer acts as an integration-specific bounded context, as shown in Figure 94.

Figure 9-4. Shared anticorruption layer



### Visual source notes

An API gateway publishes three interface versions for different downstream clients.

An API gateway can function as an anticorruption layer for downstream callers.

[Original PDF p. 262 — asset-p0262-01 no Drive](https://drive.google.com/file/d/1xCH-Zl_ieRPWzV4BrkoxPV7sUyG_z81j/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0262-01.png` · [Original PDF p. 262 — asset-p0262-02 no Drive](https://drive.google.com/file/d/1ZmtXHBmwX0bvd5uVFceHTFtcaOH5owS3/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0262-02.png`

<!-- PDF_PAGE: 263 -->

# PDF p. 263

Such bounded contexts, which are mainly in charge of transforming models for more convenient consumption by other components, are often referred to as interchange contexts .

## Asynchronous

To translate models used in asynchronous communication you can implement a message proxy : an intermediary component subscribing to messages coming from the source bounded context. The proxy will apply the required model transformations and forward the resultant messages to the target subscriber (see Figure 9-5).



In addition to translating the messages' model, the intercepting component can also reduce the noise on the target bounded context by filtering out irrelevant messages. Asynchronous model translation is essential when implementing an open host service. It's a common mistake to design and expose a published language for the model's objects and allow domain events to be published as they are, thereby exposing the bounded context's implementation model. Asynchronous translation can be used to intercept the domain events and convert them into a published language, thus providing better encapsulation of the bounded context's implementation details (see Figure 9-6). Moreover, translating messages to the published language enables differentiating between private events that are intended for the bounded context's internal needs and public events that are designed for integration with other bounded contexts. We'll revisit and expand on the topic of private/public events in Chapter 15, where we discuss the relationship between domain-driven design and event-driven architecture.

### Visual source notes

The asynchronous message translator consumes a message in one model and emits another.

[Original PDF p. 263 — asset-p0263-01 no Drive](https://drive.google.com/file/d/1O0GMT5_WIHGO0M1MnKJK4TOTFxiQNW9M/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0263-01.png`

<!-- PDF_PAGE: 264 -->

# PDF p. 264

## Figure 9-6. Domain events in a published language Fiaure Q C e a nuhlick

## [OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

An upstream open-host service translates internal domain events into a published language.

[Original PDF p. 264 — asset-p0264-01 no Drive](https://drive.google.com/file/d/1VR9oj4JlULgYE2x8vlt908KcwX9fMcNT/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0264-01.png`

<!-- PDF_PAGE: 265 -->

# PDF p. 265

## Stateful Model Translation

For more significant model transformations-for example, when the translation mechanism has to aggregate the source data or unify data from multiple sources into a single model-a stateful translation may be required. Let's discuss each of these use cases in detail.

## Aggregating incoming data

Let's say a bounded context is interested in aggregating incoming requests and processing them in batches for performance optimization. In this case, aggregation may be required both for synchronous and asynchronous requests (see Figure 9-7).

Figure 9-7. Batching requests



Another common use case for aggregation of source data is combining multiple fine-grained messages into a single message containing the unified data, as depicted in Figure 9-8.

### Visual source notes

Three individual requests are combined into one batch.

[Original PDF p. 265 — asset-p0265-01 no Drive](https://drive.google.com/file/d/1Pt63T7P0A_eYh0Y8FjGrPLBlIXgkyJ1g/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0265-01.png`

<!-- PDF_PAGE: 266 -->

# PDF p. 266

Figure 9-8. Unifying incoming events



Model transformation that aggregates incoming data cannot be implemented using an API gateway, and thus requires more elaborate, stateful processing. To track the incoming data and process it accordingly, the translation logic requires its own persistent storage (see Figure 9-9).

Figure 9-9. Stateful model transformation



In some use cases, you can avoid implementing a custom solution for a stateful translation by using off-the-shelf products; for example, a streamprocess platform (Kafka, AWS Kinesis, etc.), or a batching solution (Apache NiFi, AWS Glue, Spark, etc.).

## Unifying multiple sources

A bounded context may need to process data aggregates from multiple sources, including other bounded contexts. A typical example for this is the backend-for-frontend pattern, in which the user interface has to combine data originating from multiple services. 1

### Visual source notes

An asynchronous aggregator groups input requests before publishing a batch.

A synchronous proxy stores incoming requests and combines them into an upstream batched request.

[Original PDF p. 266 — asset-p0266-01 no Drive](https://drive.google.com/file/d/1Jon4OVpk814IXmkYLFSiNNfh3vKr_xfO/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0266-01.png` · [Original PDF p. 266 — asset-p0266-02 no Drive](https://drive.google.com/file/d/1GGP_QhIJuhX16qR8eDnl6z45vlG20Hy1/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0266-02.png`

<!-- PDF_PAGE: 267 -->

# PDF p. 267

Another example is a bounded context that must process data from multiple other contexts and implement complex business logic to process all the data. In this case, it can be beneficial to decouple the integration and business logic complexities by fronting the bounded context with an anticorruption layer that aggregates data from all other bounded contexts, as shown in Figure 9-10.

Figure 9-10. Simplifying the integration model using the anticorruption layer pattern



[OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

A stateful anticorruption layer uses storage to consolidate models from several upstream contexts.

[Original PDF p. 267 — asset-p0267-01 no Drive](https://drive.google.com/file/d/1IoZrHnH2HvLtwK5TPWMmrwcrM8gQ0J_w/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0267-01.png`

<!-- PDF_PAGE: 268 -->

# PDF p. 268

## Integrating Aggregates

In Chapter 6, we discussed that one of the ways aggregates communicate with the rest of the system is by publishing domain events. External components can subscribe to these domain events and execute their logic. But how are domain events published to a message bus? Before we get to the solution, let's examine a few common mistakes in the

event publishing process and the consequences of each approach. Consider the following code:

```
01  public class Campaign
02  {
03      ...
04      List<DomainEvent> _events;
05      IMessageBus _messageBus;
06      ...
07
08      public void Deactivate(string reason)
09      {
10          for (l in _locations.Values())
11          {
12              l.Deactivate();
13          }
14
15          IsActive = false;
16
17          var newEvent = new CampaignDeactivated(_id, reason);
18          _events.Append(newEvent);
19          _messageBus.Publish(newEvent);
20      }
21  }
```

On line 17, a new event is instantiated. On the following two lines, it is appended to the aggregate's internal list of domain events (line 18), and the event is published to the message bus (line 19). This implementation of publishing domain events is simple but wrong. Publishing the domain event right from the aggregate is bad for two reasons. First, the event will be dispatched before the aggregate's new state is committed to the database. A

<!-- PDF_PAGE: 269 -->

# PDF p. 269

subscriber may receive the notification that the campaign was deactivated,
but it would contradict the campaign’s state. Second, what if the database
transaction fails to commit because of a race condition, subsequent
aggregate logic rendering the operation invalid, or simply a technical issue
in the database? Even though the database transaction is rolled back, the
event is already published and pushed to subscribers, and there is no way to
retract it.
Let’s try something else:

  01 public class ManagementAPI
  02 {
  03      ...
  04      private readonly IMessageBus _messageBus;
  05      private readonly ICampaignRepository _repository;
  06      ...
  07      public ExecutionResult DeactivateCampaign(CampaignId id, string
  reason)
  08      {
  09          try
  10          {
  11              var campaign = repository.Load(id);
  12              campaign.Deactivate(reason);
  13              _repository.CommitChanges(campaign);
  14
  15              var events = campaign.GetUnpublishedEvents();
  16              for (IDomainEvent e in events)
  17              {
  18                  _messageBus.publish(e);
  19              }
  20              campaign.ClearUnpublishedEvents();
  21          }
  22          catch(Exception ex)
  23          {
  24              ...
  25          }
  26      }
  27 }


In the preceding listing, the responsibility of publishing new domain events
is shifted to the application layer. On lines 11 through 13, the relevant
instance of the Campaign aggregate is loaded, its Deactivate command is

### Original PDF monospaced lines

```text
01  public class ManagementAPI
02  {
03      ...
04      private readonly IMessageBus _messageBus;
05      private readonly ICampaignRepository _repository;
06      ...
07      public ExecutionResult DeactivateCampaign(CampaignId id, string
reason)
08      {
09          try
10          {
11              var campaign = repository.Load(id);
12              campaign.Deactivate(reason);
13              _repository.CommitChanges(campaign);
14
15              var events = campaign.GetUnpublishedEvents();
16              for (IDomainEvent e in events)
17              {
18                  _messageBus.publish(e);
19              }
20              campaign.ClearUnpublishedEvents();
21          }
22          catch(Exception ex)
23          {
24              ...
25          }
26      }
27  }
```

<!-- PDF_PAGE: 270 -->

# PDF p. 270

executed, and only after the updated state is successfully committed to the
database, on lines 15 through 20, are the new domain events published to
the message bus. Can we trust this code? No.
In this case, the process running the logic for some reason fails to publish
the domain events. Perhaps the message bus is down. Or the server running
the code fails right after committing the database transaction, but before
publishing the events the system will still end in an inconsistent state, which
means that the database transaction is committed, but the domain events
will never be published.
These edge cases can be addressed using the outbox pattern.

                              OceanofPDF.com

<!-- PDF_PAGE: 271 -->

# PDF p. 271

## Outbox

The outbox pattern (Figure 9-11) ensures reliable publishing of domain events using the following algorithm:

- Both the updated aggregate's state and the new domain events are committed in the same atomic transaction.
- A message relay fetches newly committed domain events from the database.
- The relay publishes the domain events to the message bus.
- Upon successful publishing, the relay either marks the events as published in the database or deletes them completely.

Figure 9-11. Outbox pattern



When using a relational database, it's convenient to leverage the database's ability to commit to two tables atomically and use a dedicated table for storing the messages, as shown in Figure 9-12.

### Visual source notes

Domain events and state commit together; the message relay later publishes unpublished events.

[Original PDF p. 271 — asset-p0271-01 no Drive](https://drive.google.com/file/d/1CeonznDJYbyHhnlxWiKuqO9fkebsTEyV/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0271-01.png`

<!-- PDF_PAGE: 272 -->

# PDF p. 272

Figure 9-12. Outbox table



When using a NoSQL database that doesn't support multidocument transactions, the outgoing domain events have to be embedded in the aggregate's record. For example:

```
{
    "campaign-id": "364b33c3-2171-446d-b652-8e5a7b2be1af",
    "state": {
        "name": "Autumn 2017",
        "publishing-state": "DEACTIVATED",
        "ad-locations": [
            ...
        ]
        ...
    },
    "outbox": [
        {
            "campaign-id": "364b33c3-2171-446d-b652-8e5a7b2be1af",
            "type": "campaign-deactivated",
            "reason": "Goals met",
            "published": false
        }
    ]
}
```

In this sample, you can see the JSON document's additional property, outbox , containing a list of domain events that have to be published.

## Fetching unpublished events

The publishing relay can fetch the new domain events in either a pull-based or push-based manner:

Pull: polling publisher

### Visual source notes

Aggregate state and an outbox table share the transaction, with a separate relay reading and publishing the outbox.

[Original PDF p. 272 — asset-p0272-01 no Drive](https://drive.google.com/file/d/1yThlcP4mdvsLeYr429QIAXe4qx6pRSpp/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0272-01.png`

<!-- PDF_PAGE: 273 -->

# PDF p. 273

The relay can continuously query the database for unpublished events. Proper indexes have to be in place to minimize the load on the database induced by the constant polling.

## Push: transaction log tailing

Here we can leverage the database's feature set to proactively call the publishing relay when new events are appended. For example, some relational databases enable getting notifications about updated/inserted records by tailing the database's transaction log. Some NoSQL databases expose committed changes as streams of events (e.g., AWS DynamoDB Streams).

It's important to note that the outbox pattern guarantees delivery of the messages at least once: if the relay fails right after publishing a message but before marking it as published in the database, the same message will be published again in the next iteration. Next, we'll take a look at how we can leverage the reliable publishing of domain events to overcome some of the limitations imposed by aggregate design principles.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 274 -->

# PDF p. 274

## Saga

One of the core aggregate design principles is to limit each transaction to a single instance of an aggregate. This ensures that an aggregate's boundaries are carefully considered and encapsulate a coherent set of business functionality. But there are cases when you have to implement a business process that spans multiple aggregates. Consider the following example: when an advertising campaign is activated, it should automatically submit the campaign's advertising materials to its publisher. Upon receiving the confirmation from the publisher, the campaign's publishing state should change to Published . In the case of rejection by the publisher, the campaign should be marked as Rejected . This flow spans two business entities: advertising campaign and publisher. Co-locating the entities in the same aggregate boundary would definitely be overkill, as these are clearly different business entities that have different responsibilities and may belong to different bounded contexts. Instead, this flow can be implemented as a saga. A saga is a long-running business process. It's long running not necessarily in terms of time, as sagas can run from seconds to years, but rather in terms of transactions: a business process that spans multiple transactions. The transactions can be handled not only by aggregates but by any component emitting domain events and responding to commands. The saga listens to the events emitted by the relevant components and issues subsequent commands to the other components. If one of the execution steps fails, the saga is in charge of issuing relevant compensating actions to ensure the system state remains consistent. Let's see how the advertising campaign publishing flow from the preceding example can be implemented as a saga, as shown in Figure 9-13.

<!-- PDF_PAGE: 275 -->

# PDF p. 275

Figure 9-13. Saga



To implement the publishing process, the saga has to listen to the CampaignActiva⁠ ted event from the Campaign aggregate and the PublishingConfirmed and PublishingRejected events from the AdPublishing bounded context. The saga has to execute the SubmitAdvertisement command on AdPublishing , and the TrackPublishingConfirmation and TrackPublishingRejection commands on the Campaign aggregate. In this example, the TrackPublishingRejection command acts as a compensation action that will ensure that the advertising campaign is not listed as active. Here is the code:

```
public class CampaignPublishingSaga { private readonly ICampaignRepository _repository; private readonly IPublishingServiceClient _publishingService; ... public void Process(CampaignActivated @event) { var campaign = _repository.Load(@event.CampaignId); var advertisingMaterials = campaign.GenerateAdvertisingMaterials(); _publishingService.SubmitAdvertisement(@event.CampaignId, advertisingMaterials); } public void Process(PublishingConfirmed @event)
```

### Original PDF monospaced lines

```text
public class CampaignPublishingSaga
{
    private readonly ICampaignRepository _repository;
    private readonly IPublishingServiceClient _publishingService;
    ...
```

```text
public void Process(CampaignActivated @event)
{
    var campaign = _repository.Load(@event.CampaignId);
    var advertisingMaterials = campaign.GenerateAdvertisingMaterials();
    _publishingService.SubmitAdvertisement(@event.CampaignId,
                                          advertisingMaterials);
}
```

### Visual source notes

The campaign publishing saga reacts to CampaignActivated, requests AdPublishing, and correlates success or rejection events with the aggregate.

[Original PDF p. 275 — asset-p0275-01 no Drive](https://drive.google.com/file/d/1TtpXuHNPEzHi9OlXieE3_roY9jsVEmkS/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0275-01.png`

<!-- PDF_PAGE: 276 -->

# PDF p. 276

```
{ var campaign = _repository.Load(@event.CampaignId); campaign.TrackPublishingConfirmation(@event.ConfirmationId); _repository.CommitChanges(campaign); } public void Process(PublishingRejected @event) { var campaign = _repository.Load(@event.CampaignId); campaign.TrackPublishingRejection(@event.RejectionReason); _repository.CommitChanges(campaign); } }
```

The preceding example relies on the messaging infrastructure to deliver the relevant events, and it reacts to the events by executing the relevant commands. This is an example of a relatively simple saga: it has no state. You will encounter sagas that do require state management; for example, to track the executed operations so that relevant compensating actions can be issued in case of a failure. In such a situation, the saga can be implemented as an event-sourced aggregate, persisting the complete history of received events and issued commands. However, the command execution logic should be moved out of the saga itself and executed asynchronously, similar to the way domain events are dispatched in the outbox pattern:

```
public class CampaignPublishingSaga { private readonly ICampaignRepository _repository; private readonly IList<IDomainEvent> _events; ... public void Process(CampaignActivated activated) { var campaign = _repository.Load(activated.CampaignId); var advertisingMaterials = campaign.GenerateAdvertisingMaterials(); var commandIssuedEvent = new CommandIssuedEvent( target: Target.PublishingService, command: new SubmitAdvertisementCommand(activated.CampaignId, advertisingMaterials)); _events.Append(activated); _events.Append(commandIssuedEvent); }
```

### Original PDF monospaced lines

```text
{
    var campaign = _repository.Load(@event.CampaignId);
    campaign.TrackPublishingConfirmation(@event.ConfirmationId);
    _repository.CommitChanges(campaign);
}
```

```text
    public void Process(PublishingRejected @event)
    {
        var campaign = _repository.Load(@event.CampaignId);
        campaign.TrackPublishingRejection(@event.RejectionReason);
        _repository.CommitChanges(campaign);
    }
}
```

```text
public class CampaignPublishingSaga
{
    private readonly ICampaignRepository _repository;
    private readonly IList<IDomainEvent> _events;
    ...
```

```text
public void Process(CampaignActivated activated)
{
    var campaign = _repository.Load(activated.CampaignId);
    var advertisingMaterials = campaign.GenerateAdvertisingMaterials();
    var commandIssuedEvent = new CommandIssuedEvent(
        target: Target.PublishingService,
        command: new SubmitAdvertisementCommand(activated.CampaignId,
        advertisingMaterials));
```

```text
    _events.Append(activated);
    _events.Append(commandIssuedEvent);
}
```

<!-- PDF_PAGE: 277 -->

# PDF p. 277

```
public void Process(PublishingConfirmed confirmed) { var commandIssuedEvent = new CommandIssuedEvent( target: Target.CampaignAggregate, command: new TrackConfirmation(confirmed.CampaignId, confirmed.ConfirmationId)); _events.Append(confirmed); _events.Append(commandIssuedEvent); } public void Process(PublishingRejected rejected) { var commandIssuedEvent = new CommandIssuedEvent( target: Target.CampaignAggregate, command: new TrackRejection(rejected.CampaignId, rejected.RejectionReason)); _events.Append(rejected); _events.Append(commandIssuedEvent); } }
```

In this example, the outbox relay will have to execute the commands on relevant endpoints for each instance of CommandIssuedEvent . As in the case of publishing domain events, separating the transition of the saga's state from the execution of commands ensures that the commands will be executed reliably, even if the process fails at any stage.

## Consistency

Although the saga pattern orchestrates a multicomponent transaction, the states of the involved components are eventually consistent. And although the saga will eventually execute the relevant commands, no two transactions can be considered atomic. This correlates with another aggregate design principle:

Only the data within an aggregate's boundaries can be considered strongly consistent. Everything outside is eventually consistent.

### Original PDF monospaced lines

```text
public void Process(PublishingConfirmed confirmed)
{
    var commandIssuedEvent = new CommandIssuedEvent(
        target: Target.CampaignAggregate,
        command: new TrackConfirmation(confirmed.CampaignId,
                                       confirmed.ConfirmationId));
```

```text
    _events.Append(confirmed);
    _events.Append(commandIssuedEvent);
}
```

```text
public void Process(PublishingRejected rejected)
{
    var commandIssuedEvent = new CommandIssuedEvent(
        target: Target.CampaignAggregate,
        command: new TrackRejection(rejected.CampaignId,
                                    rejected.RejectionReason));
```

```text
        _events.Append(rejected);
        _events.Append(commandIssuedEvent);
    }
}
```

<!-- PDF_PAGE: 278 -->

# PDF p. 278

Use this as a guiding principle to make sure you are not abusing sagas to compensate for improper aggregate boundaries. Business operations that have to belong to the same aggregate require strongly consistent data. The saga pattern is often confused with another pattern: process manager. Although the implementation is similar, these are different patterns. In the next section, we'll discuss the purpose of the process manager pattern and how it differs from the saga pattern.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 279 -->

# PDF p. 279

## Process Manager

The saga pattern manages simple, linear flow. Strictly speaking, a saga matches events to the corresponding commands. In the examples we used to demonstrate saga implementations, we actually implemented simple matching of events to commands:

- CampaignActivated event to PublishingService.SubmitAdvertisement command
- PublishingConfirmed event to Campaign.TrackConfirmation command
- PublishingRejected event to Campaign.TrackRejection command

The process manager pattern, shown in Figure 9-14, is intended to implement a business-logic-based process. It is defined as a central processing unit that maintains the state of the sequence and determines the next processing steps. 2

Figure 9-14. Process manager



As a simple rule of thumb, if a saga contains if-else statements to choose the correct course of action, it is probably a process manager.

### Visual source notes

The application instantiates a process manager that manages its own state and coordinates target components.

[Original PDF p. 279 — asset-p0279-01 no Drive](https://drive.google.com/file/d/1TvwjbZB8w2hc6f0oJkyOyNwcKwFsOUXx/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0279-01.png`

<!-- PDF_PAGE: 280 -->

# PDF p. 280

Another difference between a process manager and a saga is that a saga is instantiated implicitly when a particular event is observed, as in CampaignActivated in the preceding examples. A process manager, on the other hand, cannot be bound to a single source event. Instead, it's a coherent business process consisting of multiple steps. Hence, a process manager has to be instantiated explicitly. Consider the following example: Booking a business trip starts with the routing algorithm choosing the most cost-effective flight route and asking the employee to approve it. In case the employee prefers a different route, their direct manager needs to approve it. After the flight is booked, one of the preapproved hotels has to be booked for the appropriate dates. If no hotels are available, the flight tickets have to be canceled. In this example, there is no central entity to trigger the trip booking process. The trip booking is the process and it has to be implemented as a process

manager (see Figure 9-15).

Figure 9-15. Trip booking process manager



From an implementation perspective, process managers are often implemented as aggregates, either state based or event sourced. For

### Visual source notes

A trip-booking process manager persists state while coordinating routing, flights, hotels and approval tracking.

[Original PDF p. 280 — asset-p0280-01 no Drive](https://drive.google.com/file/d/1DNScl58hdvjvOoBdhqDvmtuF7RZNUT3E/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0280-01.png`

<!-- PDF_PAGE: 281 -->

# PDF p. 281

example:

```
public class BookingProcessManager { private readonly IList<IDomainEvent> _events; private BookingId _id; private Destination _destination; private TripDefinition _parameters; private EmployeeId _traveler; private Route _route; private IList<Route> _rejectedRoutes; private IRoutingService _routing; ... public void Initialize(Destination destination, TripDefinition parameters, EmployeeId traveler) { _destination = destination; _parameters = parameters; _traveler = traveler; _route = _routing.Calculate(destination, parameters); var routeGenerated = new RouteGeneratedEvent( BookingId: _id, Route: _route); var commandIssuedEvent = new CommandIssuedEvent( command: new RequestEmployeeApproval(_traveler, _route) ); _events.Append(routeGenerated); _events.Append(commandIssuedEvent); } public void Process(RouteConfirmed confirmed) { var commandIssuedEvent = new CommandIssuedEvent( command: new BookFlights(_route, _parameters) ); _events.Append(confirmed); _events.Append(commandIssuedEvent); } public void Process(RouteRejected rejected) {
```

### Original PDF monospaced lines

```text
public class BookingProcessManager
{
    private readonly IList<IDomainEvent> _events;
    private BookingId _id;
    private Destination _destination;
    private TripDefinition _parameters;
    private EmployeeId _traveler;
    private Route _route;
    private IList<Route> _rejectedRoutes;
    private IRoutingService _routing;
    ...
```

```text
public void Initialize(Destination destination,
                       TripDefinition parameters,
                       EmployeeId traveler)
{
    _destination = destination;
    _parameters = parameters;
    _traveler = traveler;
    _route = _routing.Calculate(destination, parameters);
```

```text
var routeGenerated = new RouteGeneratedEvent(
    BookingId: _id,
    Route: _route);
```

```text
var commandIssuedEvent = new CommandIssuedEvent(
    command: new RequestEmployeeApproval(_traveler, _route)
);
```

```text
    _events.Append(routeGenerated);
    _events.Append(commandIssuedEvent);
}
```

```text
public void Process(RouteConfirmed confirmed)
{
    var commandIssuedEvent = new CommandIssuedEvent(
        command: new BookFlights(_route, _parameters)
    );
```

```text
    _events.Append(confirmed);
    _events.Append(commandIssuedEvent);
}
```

```text
public void Process(RouteRejected rejected)
{
```

<!-- PDF_PAGE: 282 -->

# PDF p. 282

```
var commandIssuedEvent = new CommandIssuedEvent( command: new RequestRerouting(_traveler, _route) ); _events.Append(rejected); _events.Append(commandIssuedEvent); } public void Process(ReroutingConfirmed confirmed) { _rejectedRoutes.Append(route); _route = _routing.CalculateAltRoute(destination, parameters, rejectedRoutes); var routeGenerated = new RouteGeneratedEvent( BookingId: _id, Route: _route); var commandIssuedEvent = new CommandIssuedEvent( command: new RequestEmployeeApproval(_traveler, _route) ); _events.Append(confirmed); _events.Append(routeGenerated); _events.Append(commandIssuedEvent); } public void Process(FlightBooked booked) { var commandIssuedEvent = new CommandIssuedEvent( command: new BookHotel(_destination, _parameters) ); _events.Append(booked); _events.Append(commandIssuedEvent); } ... }
```

In this example, the process manager has its explicit ID and persistent state, describing the trip that has to be booked. As in the earlier example of a saga pattern, the process manager subscribes to events that control the workflow ( RouteConfirmed , RouteRejected , ReroutingConfirmed , etc.), and it instantiates events of type CommandIssuedEvent that will be processed by an outbox relay to execute the actual commands.

### Original PDF monospaced lines

```text
var commandIssuedEvent = new CommandIssuedEvent(
    command: new RequestRerouting(_traveler, _route)
);
```

```text
    _events.Append(rejected);
    _events.Append(commandIssuedEvent);
}
```

```text
public void Process(ReroutingConfirmed confirmed)
{
    _rejectedRoutes.Append(route);
    _route = _routing.CalculateAltRoute(destination,
                                        parameters, rejectedRoutes);
    var routeGenerated = new RouteGeneratedEvent(
        BookingId: _id,
        Route: _route);
```

```text
var commandIssuedEvent = new CommandIssuedEvent(
    command: new RequestEmployeeApproval(_traveler, _route)
);
```

```text
    _events.Append(confirmed);
    _events.Append(routeGenerated);
    _events.Append(commandIssuedEvent);
}
```

```text
public void Process(FlightBooked booked)
{
    var commandIssuedEvent = new CommandIssuedEvent(
        command: new BookHotel(_destination, _parameters)
    );
```

```text
    _events.Append(booked);
    _events.Append(commandIssuedEvent);
}
```

```text
    ...
}
```

<!-- PDF_PAGE: 283 -->

# PDF p. 283

## [OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 284 -->

# PDF p. 284

## Conclusion

In this chapter, you learned the different patterns for integrating a system's components. The chapter began by exploring patterns for model translations that can be used to implement anticorruption layers or open-host services. We saw that translations can be handled on the fly or can follow a more complex logic, requiring state tracking. The outbox pattern is a reliable way to publish aggregates' domain events. It ensures that domain events are always going to be published, even in the face of different process failures. The saga pattern can be used to implement simple cross-component business processes. More complex business processes can be implemented using the process manager pattern. Both patterns rely on asynchronous reactions to domain events and the issuing of commands.

## [OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 285 -->

# PDF p. 285

## Exercises

1. Which bounded context integration pattern requires implementation of model transformation logic?
- a. Conformist
- b. Anticorruption layer
- c. Open-host service
- d. B and C
2. What is the goal of the outbox pattern?
- a. Decouple messaging infrastructure from the system's business logic layer
- b. Reliably publish messages
- c. Support implementation of the event-sourced domain model pattern
- d. A and C
3. Apart from publishing messages to a message bus, what are other possible use cases for the outbox pattern?
4. What are the differences between the saga and process manager patterns?
- a. A process manager requires explicit instantiation, while a saga is executed when a relevant domain event is published.
- b. Contrary to a process manager, a saga never requires persistence of its execution state.
- c. A saga requires the components it manipulates to implement the event sourcing pattern, while a process manager doesn't.

<!-- PDF_PAGE: 286 -->

# PDF p. 286

- d. The process manager pattern is suitable for complex business workflows.
- e. A and D are correct.





|   1 | Richardson, C. (2019). Microservice Patterns: With Examples in Java . New York: Manning Publications.                                            |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------|
|   2 | Hohpe, G., & Woolf, B. (2003). Enterprise Integration Patterns: Designing, Building, and Deploying Messaging Solutions . Boston: Addison-Wesley. |

[OceanofPDF.com](https://oceanofpdf.com/)
