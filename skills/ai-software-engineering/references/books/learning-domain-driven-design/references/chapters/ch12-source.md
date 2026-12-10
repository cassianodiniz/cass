# EventStorming

<!-- PDF_PAGE: 340 -->

# PDF p. 340

## Chapter 12. EventStorming

In this chapter, we will take a break from discussing software design patterns and techniques. Instead, we will focus on a low-tech modeling process called EventStorming . This process brings together the core aspects of domain-driven design that we covered in the preceding chapters. You will learn the EventStorming process, how to facilitate an EventStorming workshop, and how to leverage EventStorming to effectively share domain knowledge and build a ubiquitous language.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 341 -->

# PDF p. 341

## What Is EventStorming?

EventStorming is a low-tech activity for a group of people to brainstorm and rapidly model a business process. In a sense, EventStorming is a tactical tool for sharing business domain knowledge. An EventStorming session has a scope : the business process that the group is interested in exploring. The participants are exploring the process as a series of domain events, represented by sticky notes, over a timeline. Step by step, the model is enhanced with additional concepts-actors, commands, external systems, and others-until all of its elements tell the story of how the business process works.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 342 -->

# PDF p. 342

## Who Should Participate in EventStorming?

Just keep in mind that the goal of the workshop is to learn as much as possible in the shortest time possible. We invite key people to the workshop, and we don't want to waste their valuable time. -Alberto Brandolini, creator of the EventStorming workshop Ideally, a diverse group of people should participate in the workshop. Indeed, anyone related to the business domain in question can participate: engineers, domain experts, product owners, testers, UI/UX designers, support personnel, and so on. As more people with different backgrounds are involved, more knowledge will be discovered. Take care not to make the group too big, however. Every participant should be able to contribute to the process, but this can be challenging for groups of more than 10 participants.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 343 -->

# PDF p. 343

## What Do You Need for EventStorming?

EventStorming is considered a low-tech workshop because it is done using a pen and paper-a lot of paper, actually. Let's see what you need in order to facilitate an EventStorming session:

## Modeling space

First, you need a large modeling space. A whole wall covered with butcher paper makes the best modeling space, as shown in Figure 12-1. A large whiteboard can fit the purpose as well, but it has to be as big as possible-you will need all the modeling space you can get.

## Sticky notes

Next, you need lots of sticky notes of different colors. The notes will be used to represent different concepts of the business domain, and every participant should be able to add them freely, so make sure you have enough colors and enough for everyone. The colors that are traditionally used for EventStorming are described in the next section. It's best to stick to these conventions, if possible, to be consistent with all of the currently available EventStorming books and trainings.

## Markers

You'll also need markers that you can use to write on the sticky notes. Again, supplies shouldn't be a bottleneck for knowledge sharing-there should be enough markers for all participants.

## Snacks

<!-- PDF_PAGE: 344 -->

# PDF p. 344

A typical EventStorming session lasts about two to four hours, so bring some healthy snacks for energy replenishment.

## Room

Finally, you need a spacious room. Ensure there isn't a huge table in the middle that will prevent participants from moving freely and observing the modeling space. Also, chairs are a big no-no for EventStorming sessions. You want people to participate and share knowledge, not sit in a corner and zone out. Therefore, if possible, take the chairs out of the room. 1

Figure 12-1. Modeling space for EventStorming



[OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

EventStorming starts with a large shared modeling surface and room for participants.

[Original PDF p. 344 — asset-p0344-01 no Drive](https://drive.google.com/file/d/1tMe2lFi4bVdz_qan1nXHUPbnFWlHuAiA/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0344-01.png`

<!-- PDF_PAGE: 345 -->

# PDF p. 345

## The EventStorming Process

An EventStorming workshop is usually conducted in 10 steps. During each step, the model is enriched with additional information and concepts.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 346 -->

# PDF p. 346

## Step 1: Unstructured Exploration

EventStorming starts with a brainstorm of the domain events related to the business domain being explored. A domain event is something interesting that has happened in the business. It's important to formulate domain events in the past tense (see Figure 12-2)-they are describing things that have already happened.

Figure 12-2. Unstructured exploration



During this step, all participants are grabbing a bunch of orange sticky notes, writing down whatever domain events come to mind, and sticking them to the modeling surface.

At this early stage, there is no need to worry about ordering events, or even about redundancy. This step is all about brainstorming the possible things that can happen in the business domain.

The group should continue generating domain events until the rate of adding new ones slows significantly.

[OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

Participants place an unordered set of domain events written in past tense.

[Original PDF p. 346 — asset-p0346-01 no Drive](https://drive.google.com/file/d/1NksnJRW1Te5GnRzMTCpd7jUQl4DuUPLm/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0346-01.png`

<!-- PDF_PAGE: 347 -->

# PDF p. 347

## Step 2: Timelines

Next, the participants go over the generated domain events and organize them in the order in which they occur in the business domain. The events should start with the 'happy path scenario': the flow that describes a successful business scenario. Once the 'happy path' is done, alternative scenarios can be added-for example, paths where errors are encountered or different business decisions are taken. The flow branching can be expressed as two flows coming from the preceding event or with arrows drawn on the modeling surface, as

shown in Figure 12-3.

Figure 12-3. Flows of events



This step is also the time to fix incorrect events, remove duplicates, and of course, add missing events if necessary.

## [OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

Varying outcomes split one timeline into alternative flows.

[Original PDF p. 347 — asset-p0347-01 no Drive](https://drive.google.com/file/d/1nT5VAhSJXBg__t3xsltbz-hfzHwfPFO8/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0347-01.png`

<!-- PDF_PAGE: 348 -->

# PDF p. 348

## Step 3: Pain Points

Once you have the events organized in a timeline, use this broad view to identify points in the process that require attention. These can be bottlenecks, manual steps that require automation, missing documentation, or missing domain knowledge. It's important to make these inefficiencies explicit so that it will be easy to afterward. The pain points are marked with rotated (diamond) pink sticky

return to them as the EventStorming session progresses, or to address them notes, as illustrated in Figure 12-4.

Figure 12-4. A diamond-shaped pink sticky note, which points to an aspect of the process that requires attention: missing domain knowledge about how the airfare prices are compared during the booking process



Of course, this step is not the only opportunity to track pain points. As a facilitator, be aware of the participants' comments throughout the process. When an issue or a concern is raised, document it as a pain point.

### Visual source notes

A pain-point note records how flight prices are compared and leaves the timeline intact.

[Original PDF p. 348 — asset-p0348-01 no Drive](https://drive.google.com/file/d/1T2dE1sOY-NqiC2p1eI17jLdeOiDwG_Je/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0348-01.png`

<!-- PDF_PAGE: 349 -->

# PDF p. 349

## [OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 350 -->

# PDF p. 350

## Step 4: Pivotal Events

Once you have a timeline of events augmented with pain points, look for significant business events indicating a change in context or phase. These are called pivotal events and are marked with a vertical bar dividing the events before and after the pivotal event. For example, 'shopping cart initialized,' 'order initialized,' 'order shipped,' 'order delivered,' and 'order returned' represent significant changes in the process of making an order, as shown in Figure 12-5.



Figure 12-5. Pivotal events denoting context changes in the flow of events

Pivotal events are an indicator of potential bounded context boundaries.

[OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

Pivotal events mark boundaries between narrative sections of the timeline.

[Original PDF p. 350 — asset-p0350-01 no Drive](https://drive.google.com/file/d/1SSq1-0DfVj9GEKrNh_3FCrVZQvyBz9iU/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0350-01.png`

<!-- PDF_PAGE: 351 -->

# PDF p. 351

## Step 5: Commands

Whereas a domain event describes something that has already happened, a command describes what triggered the event or flow of events. Commands describe the system's operations and, contrary to domain events, are formulated in the imperative. For example:

- Publish campaign
- Roll back transaction
- Submit order

Commands are written on light blue sticky notes and placed on the modeling space before the events they can produce. If a particular command is executed by an actor in a specific role, the actor information is added to the command on a small yellow sticky note, as illustrated in Figure 12-6. The actor represents a user persona within the business domain, such as customer, administrator, or editor. Naturally, not all commands will have an associated actor. Therefore, add the actor information only where it's obvious. In the next step we will augment the model with additional entities that can trigger commands.

<!-- PDF_PAGE: 352 -->

# PDF p. 352

Figure 12-6. The 'Submit Order' command, executed by the customer (actor) and followed by the 'Order initialized,' 'Shipping cost calculated,' and 'Order shipped' events

## [OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

A customer actor submits an order command leading to events on the timeline.

[Original PDF p. 352 — asset-p0352-01 no Drive](https://drive.google.com/file/d/111gzcAHfzTu-AS6_6mKXr94SVAj3dd8d/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0352-01.png`

<!-- PDF_PAGE: 353 -->

# PDF p. 353

## Step 6: Policies

Almost always, some commands are added to the model but have no specific actor associated with them. During this step, you look for automation policies that might execute those commands. An automation policy is a scenario in which an event triggers the execution of a command. In other words, a command is automatically executed when a specific domain event occurs. connecting events to commands, as shown by the 'Policy' sticky note in

On the modeling surface, policies are represented as purple sticky notes Figure 12-7.

Figure 12-7. An automation policy that triggers the 'Ship Order' command when the 'Shipment Approved' event is observed



### Visual source notes

The shipment-approved event triggers a policy that executes the ship-order command.

[Original PDF p. 353 — asset-p0353-01 no Drive](https://drive.google.com/file/d/1Z_DS9xmCGIkzcR02ncAELYQNyyknaNDT/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0353-01.png`

<!-- PDF_PAGE: 354 -->

# PDF p. 354

If the command in question should be triggered only if some decision criteria is met, you can specify the decision criteria explicitly on the policy sticky note. For example, if you need to trigger the escalate command after the 'complaint received' event, but only if the complaint was received from a VIP customer, you can explicitly state the 'only for VIP customers' condition on the policy sticky. If the events and commands are far apart, you can draw an arrow on the modeling surface to connect them.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 355 -->

# PDF p. 355

## Step 7: Read Models

A read model is the view of data within the domain that the actor uses to make a decision to execute a command. This can be one of the system's screens, a report, a notification, and so on. The read models are represented by green sticky notes (see the 'Shopping cart' note in Figure 12-8) with a short description of the source of information needed to support the actor's decision. Since a command is executed after the actor has viewed the read model, on the modeling surface the read models are positioned before the commands.

Figure 12-8. The view of the 'Shopping cart' (read model) needed for the customer (actor) to make their decision to submit the order (command)



[OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

Shopping cart is the read model a customer uses to decide on the Submit order command.

[Original PDF p. 355 — asset-p0355-01 no Drive](https://drive.google.com/file/d/1_ElFhrzxt9sQJnGHAbLKssR99zHO88D4/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0355-01.png`

<!-- PDF_PAGE: 356 -->

# PDF p. 356

## Step 8: External Systems

This step is about augmenting the model with external systems. An external system is defined as any system that is not a part of the domain being explored. It can execute commands (input) or can be notified about events (output).

The external systems are represented by pink sticky notes. In Figure 12-9, the CRM (external system) triggers execution of the 'Ship Order' command. When the shipment is approved (event), it is communicated to the CRM (external system) through a policy.

Figure 12-9. External system triggering execution of a command (left) and approval of the event being communicated to the external system (right)



By the end of this step, all commands should either be executed by actors, triggered by policies, or called by external systems.

[OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

An external CRM can initiate a command or receive a notification through a policy.

[Original PDF p. 356 — asset-p0356-01 no Drive](https://drive.google.com/file/d/1UCa9ZfLGUke6ejLjm0o_olo1Ux-IWJ4k/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0356-01.png`

<!-- PDF_PAGE: 357 -->

# PDF p. 357

## Step 9: Aggregates

Once all the events and commands are represented, the participants can start thinking about organizing related concepts in aggregates. An aggregate receives commands and produces events.

Aggregates are represented as large yellow sticky notes, with commands on

the left and events on the right, as depicted in Figure 12-10.

Figure 12-10. Commands and domain events organized in an aggregate



[OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

Commands and resulting events gather around the aggregate that enforces its rules.

[Original PDF p. 357 — asset-p0357-01 no Drive](https://drive.google.com/file/d/1ATPgr8fU0rR5ay7e3T5RJ-bmgC-5qbAM/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0357-01.png`

<!-- PDF_PAGE: 358 -->

# PDF p. 358

## Step 10: Bounded Contexts

The last step of an EventStorming session is to look for aggregates that are related to each other, either because they represent closely related functionality or because they're coupled through policies. The groups of aggregates form natural candidates for bounded contexts' boundaries, as shown in Figure 12-11.

Figure 12-11. A possible decomposition of the resultant system into bounded contexts



[OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

Relationships among events, policies and commands reveal groups of language, behavior and models.

[Original PDF p. 358 — asset-p0358-01 no Drive](https://drive.google.com/file/d/1YiXNNpkQxlztmT5aei49uIvCrKPJ55XA/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0358-01.png`

<!-- PDF_PAGE: 359 -->

# PDF p. 359

## Variants

Alberto Brandolini, the creator of the EventStorming workshop, defines the EventStorming process as guidance , not hard rules . You are free to experiment with the process to find the 'recipe' that works best for you. In my experience, when introducing EventStorming in an organization I prefer to start by exploring the big picture of the business domain by following steps 1 (chaotic exploration) through 4 (pivotal events). The resultant model covers a wide range of the company's business domain, builds a strong foundation for ubiquitous languages, and outlines possible boundaries for bounded contexts. After gaining the big picture and identifying the different business processes, we continue to facilitate a dedicated EventStorming session for each relevant business process-this time, following all the steps to model the complete process. At the end of a full EventStorming session, you will have a model describing the business domain's events, commands, aggregates, and even possible bounded contexts. However, all of these are just nice bonuses. The real value of an EventStorming session is the process itself-the sharing of knowledge among different stakeholders, alignment of their mental models of the business, discovery of conflicting models, and, last but not least, formulation of the ubiquitous language. The resultant model can be adopted as a basis for implementing an eventsourced domain model. The decision of whether to go that route or not depends on your business domain. If you decide to implement the eventsourced domain model, you have the bounded context boundaries, the aggregates, and of course, the blueprint of the required domain events.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 360 -->

# PDF p. 360

## When to Use EventStorming

The workshop can be facilitated for many reasons: Build a ubiquitous language As the group cooperates in building the model of the business process, they instinctively synchronize the terminology and start using the same language. Model the business process An EventStorming session is an effective way to build a model of the business process. Since it is based on DDD-oriented building blocks, it is also an effective way to discover the boundaries of aggregates and bounded contexts. Explore new business requirements You can use EventStorming to ensure that all the participants are on the same page regarding the new functionality and reveal edge cases not covered by the business requirements. Recover domain knowledge Over time, domain knowledge can get lost. This is especially acute in legacy systems that require modernization. EventStorming is an effective way to merge the knowledge held by each participant into a single coherent picture.

## Explore ways to improve an existing business process

<!-- PDF_PAGE: 361 -->

# PDF p. 361

Having an end-to-end view of a business process provides the perspective needed to notice inefficiencies and opportunities to improve the process.

## Onboard new team members

Facilitating an EventStorming session together with new team members is a great way to expand their domain knowledge.

In addition to when to use EventStorming, it's important to mention when not to use it. EventStorming will be less successful when the business process you're exploring is simple or obvious, such as following a series of sequential steps without any interesting business logic or complexity.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 362 -->

# PDF p. 362

## Facilitation Tips

When facilitating an EventStorming session with a group of people who have never done EventStorming before, I prefer to start with a quick overview of the process. I explain what we are about to do, the business process we are about to explore, and the modeling elements we will use in the workshop. As we go through the elements-domain events, commands, actors, and so on-I build a legend, depicted in Figure 12-12, using the sticky notes we will use and labels to help the participants remember the color code. The legend should be visible to all participants during the workshop.

Figure 12-12. Legend depicting the various elements of the EventStorming process written on the corresponding sticky notes



[OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

EventStorming notation legend includes event, command, actor, policy, read model, aggregate, external system, pain point and pivotal event.

[Original PDF p. 362 — asset-p0362-01 no Drive](https://drive.google.com/file/d/11UUvdeY5O7Q5dmO8z2l35XGYOjIpefDx/view?usp=drivesdk) `Imagens/learning-domain-driven-design/asset-p0362-01.png`

<!-- PDF_PAGE: 363 -->

# PDF p. 363

## Watch the Dynamics

As the workshop progresses, it's important to track the energy of the group. If the dynamics are slowing down, see whether you can reignite the process by asking questions or whether it's time to advance to the next stage of the workshop. Remember that EventStorming is a group activity, so ensure that it is handled as such. Make sure everyone has a chance to participate in the modeling and the discussion. If you notice that some participants are shying away from the group, try to involve them in the process by asking questions about the current state of the model. EventStorming is an intense activity, and at some point, the group will need a break. Don't resume the session until all the participants are back in the room. Resume the process by going through the current state of the model to return the group to a collaborative modeling mood.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 364 -->

# PDF p. 364

## Remote EventStorming

EventStorming was invented as a low-tech activity in which people interact and learn together in the same room. The creator of the workshop, Alberto Brandolini, has often objected to conducting EventStorming remotely because it's impossible to achieve the same levels of participation, and hence, collaboration and knowledge sharing, when the group is not colocated. However, with the onset of the COVID-19 pandemic in 2020, it became impossible to have in-person meetings and do EventStorming as it was meant to be done. A number of tools attempted to enable collaboration and facilitation of remote EventStorming sessions. At the time of this writing, the most notable of them is miro.com. Be more patient when doing online EventStorming and take into account the less effective communication that results. In addition, my experience shows that remote EventStorming sessions are more effective with a smaller number of participants. While as many as 10 people can attend an in-person EventStorming session, I prefer to limit online sessions to five participants. When you need more participants to contribute their knowledge, you can facilitate multiple sessions, and afterward compare and merge the resultant models. When the situation allows, return to in-person EventStorming.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 365 -->

# PDF p. 365

## Conclusion

EventStorming is a collaboration-based workshop for modeling business processes. Apart from the resultant models, its primary benefit is knowledge sharing. By the end of the session, all the participants will synchronize their mental models of the business process and take the first steps toward using a ubiquitous language. EventStorming is like riding a bicycle. It's much easier to learn by doing it than to read about it in a book. Nevertheless, the workshop is fun and easy to facilitate. You don't need to be an EventStorming black belt to get started. Just facilitate the session, follow the steps, and learn during the process.

## [OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 366 -->

# PDF p. 366

## Exercises

1. Who should be invited to an EventStorming session?
- a. Software engineers
- b. Domain experts
- c. QA engineers
- d. All stakeholders having knowledge of the business domain that you want to explore
2. When is it a good opportunity to facilitate an EventStorming session?
- a. To build a ubiquitous language.
- b. To explore a new business domain.
- c. To recover lost knowledge of a brownfield project.
- d. To introduce new team members.
- e. To discover ways to optimize the business process.
- f. All of the above answers are correct.
3. What outcomes can you expect from an EventStorming session?
- a. A better shared understanding of the business domain
- b. A strong foundation for a ubiquitous language
- c. Uncovered white spots in the understanding of the business domain
- d. An event-based model that can be used to implement a domain model
- e. All of the above, but depending on the session's purpose

<!-- PDF_PAGE: 367 -->

# PDF p. 367

- 1 Of course, that's not a hard rule. Leave a few chairs if some of the participants find it hard to be on their feet for so long.



## [OceanofPDF.com](https://oceanofpdf.com/)
