# Preface

<!-- PDF_PAGE: 8 -->

# PDF p. 8

## Preface

I vividly remember the day I started my first real software engineering job. I was both ecstatic and terrified. After hacking software for local businesses during my high school years, I was eager to become a 'real programmer' and write some code for one of the country's largest outsourcing companies. In my first days there, my new colleagues were showing me the ropes. After setting up the corporate email and going through the time-tracking system, we finally moved on to the interesting stuff: the company's coding style and standards. I was told that 'here, we always write well-designed code and use the layered architecture.' We went through the definition of each of the three layers-the data access, business logic, and presentation layers-and then discussed the technologies and frameworks for addressing the layers' needs. Back then, the accepted solution for storing data was Microsoft SQL Server 2000, and it was integrated using ADO.NET in the data access layer. The presentation layer rocked either WinForms for desktop applications or ASP.NET WebForms for the web. We spent quite some time on these two layers, so I was puzzled when the business logic layer didn't get any

attention: 'But what about the business logic layer?' 'That one is straightforward. Here is where you implement the business logic.' 'But what is business logic?' 'Oh, business logic is all the loops and 'if-else' statements you need in order to implement the requirements.' That day I began my journey to find out what exactly business logic is and how on earth it should be implemented in well-designed code. It took me more than three years to finally find the answer.

<!-- PDF_PAGE: 9 -->

# PDF p. 9

The answer was in Eric Evans's seminal book, Domain-Driven Design: Tackling Complexity in the Heart of Software . It turned out that I wasn't wrong. Business logic is indeed important: it is the heart of software! Unfortunately, however, it took me another three years to understand the wisdom Eric shared. The book is very advanced, and the fact that English is my third language didn't help. Eventually, though, everything fell into place, and I made peace with the domain-driven design (DDD) methodology. I learned the principles and patterns of DDD, the intricacies of modeling and implementing the business logic, and how to tackle the complexity in the heart of the software that I was building. Despite the obstacles, it definitely was worth it. Getting into domain-driven design was a career-changing experience for me.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 10 -->

# PDF p. 10

## Why I Wrote This Book

Over the past 10 years, I have introduced domain-driven design to my colleagues at different companies, conducted in-person classes, and taught online courses. The teaching perspective not only helped me deepen my knowledge, but also allowed me to optimize the way I explain the principles and patterns of domain-driven design. As often happens, teaching is even more challenging than learning. I'm a huge fan of Eliyahu M. Goldratt's work and teachings. Eliyahu used to say that even the most complex systems are inherently simple when viewed from the right angle. During my years of teaching DDD, I was looking for a model of the methodology that would uncover the inherent simplicity of domain-driven design. This book is the result of my efforts. Its goal is to democratize domaindriven design; make it easier to understand and more accessible to employ. I believe that the DDD methodology is absolutely invaluable, especially when designing modern software systems. This book will give you just enough tools to start applying domain-driven design in your day-to-day work.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 11 -->

# PDF p. 11

## Who Should Read This Book

I believe that knowledge of domain-driven design principles and patterns will be useful for software engineers at all levels: junior, senior, staff, and principal. Not only does DDD provide tools and techniques for modeling and effectively implementing software, it also illuminates an oftenoverlooked aspect of software engineering: the context. Equipped with the knowledge of the system's business problem, you will be much more effective at choosing the appropriate solution. A solution that is not underor over-engineered, but addresses business needs and goals. Domain-driven design is even more important for software architects, and even more so for aspiring software architects. Its strategic design decision tools will help you decompose a large system into components-services, microservices, or subsystems-and design how the components are integrated with one another to form a system. Ultimately, in this book we will discuss not only how to design software, but also how to co-evolve the design with changes in its business context. That crucial aspect of software engineering will help you keep the system's design 'in shape' over time and prevent its degradation into a big ball of mud.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 12 -->

# PDF p. 12

## Navigating the Book

This book is divided into four parts: strategic design, tactical design, DDD in practice, and DDD's relationships to other methodologies and patterns. In Part I, we cover tools and techniques for making large-scale software design decisions. In Part II, we focus on the code: the different ways to implement a system's business logic. Part III discusses techniques and strategies for applying DDD in real-life projects. Part IV continues the discussion of domain-driven design, but this time in the context of other methodologies and patterns.

Here is a short summary of what you will find in each chapter:

- Chapter 1 establishes the context of a software engineering project: the business domain, its goals, and how the software is intended to support them.
- Chapter 2 introduces the notion of a 'ubiquitous language': domaindriven design's practice for effective communication and knowledge sharing.
- Chapter 3 discusses how to tackle the complexity of business domains and design the system's high-level architectural components: bounded contexts.
- Chapter 4 explores the different patterns of organizing the communication and integration between the bounded contexts.
- Chapter 5 starts the discussion of business logic implementation patterns with two patterns addressing the cases of simple business logic.
- Chapter 6 advances from simple to complex business logic and introduces the domain model pattern for tackling its complexity.
- Chapter 7 adds the perspective of time and introduces an even more advanced way to model and implement business logic: the event-

<!-- PDF_PAGE: 13 -->

# PDF p. 13

- sourced domain model.
- Chapter 8 shifts the focus to a higher level and describes three architectural patterns for structuring components.
- Chapter 9 provides the patterns needed to orchestrate the work of the system's components.
- Chapter 10 ties together the patterns discussed in the earlier chapters into a number of simple rules of thumb that streamline the process of making design decisions.
- Chapter 11 explores software design from the perspective of time and how it is supposed to change and evolve through its lifespan.
- Chapter 12 introduces EventStorming: a low-tech workshop for effectively sharing knowledge, building shared understanding, and designing software.
- Chapter 13 addresses the difficulties you may face when introducing domain-driven design to brownfield projects.
- Chapter 14 discusses the relationship between the microservices architectural style and domain-driven design: where they differ and where they complement each other.
- Chapter 15 explores domain-driven design patterns and tools in the context of the event-driven architecture.
- Chapter 16 shifts the discussion from operational systems to analytical data management systems and discusses the interplay between domain-driven design and the data mesh architecture.

All of these chapters end with a number of exercise questions to reinforce the learning. Some of the questions use the fictional company 'WolfDesk' to demonstrate the various aspects of domain-driven design. Please read the following description of WolfDesk, and return to it when you answer relevant exercise questions.

<!-- PDF_PAGE: 14 -->

# PDF p. 14

## [OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 15 -->

# PDF p. 15

## Example Domain: WolfDesk

WolfDesk provides a help desk tickets management system as a service. If your start-up company needs to provide support to your customers, with WolfDesk's solution you can get up and running in no time. WolfDesk uses a different payment model than its competitors. Instead of charging a fee per user, it allows the tenants to set up as many users as needed, and the tenants are charged for the number of support tickets opened per charging period. There is no minimum fee, and there are automatic volume discounts for certain thresholds of monthly tickets: 10% for opening more than 500 tickets, 20% for opening more than 750 tickets, and 30% for opening more than 1,000 tickets per month. To prevent tenants from abusing the business model, WolfDesk's ticket lifecycle algorithm ensures that inactive tickets are closed automatically, encouraging customers to open new tickets when further support is needed. Moreover, WolfDesk implements a fraud detection system that analyzes messages and detects cases of unrelated topics being discussed in the same ticket. To help its tenants streamline the support-related work, WolfDesk has implemented a 'support autopilot' feature. The autopilot analyzes new tickets and tries to automatically find a matching solution from the tenant's ticket history. The functionality allows for further reducing the tickets' lifespans, encouraging customers to open new tickets for further questions. WolfDesk incorporates all the security standards and measures to authenticate and authorize its tenants' users and also allows tenants to configure a single sign-on (SSO) with their existing user management systems. The administration interface allows tenants to configure the possible values for the tickets' categories, as well as a list of the tenant's products that it supports.

<!-- PDF_PAGE: 16 -->

# PDF p. 16

To be able to route new tickets to the tenant's support agents only during their working hours, WolfDesk allows the entry of each agent's shift schedule. Since WolfDesk provides its service with no minimal fee, it has to optimize its infrastructure in a way that minimizes the costs of onboarding a new tenant. To do that, WolfDesk leverages serverless computing, which allows it to elastically scale its compute resources based on the operations on active tickets.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 17 -->

# PDF p. 17

## Conventions Used in This Book

The following typographical conventions are used in this book:

## Italic

Indicates new terms, URLs, email addresses, filenames, and file extensions.

## Constant width

Used for program listings, as well as within paragraphs to refer to program elements such as variable or function names, databases, data types, environment variables, statements, and keywords.

NOTE

This element signifies a general note.

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 18 -->

# PDF p. 18

## Using Code Examples

Supplemental material (code examples, exercises, etc.) is available for download at https://learning-ddd.com . All the code samples presented in the book are implemented in the C# language. Generally, the code samples you see in the chapters are excerpts demonstrating the discussed concepts. Of course, the concepts and techniques discussed in the book are not limited to the C# language or to the object-oriented programming approach. Everything is relevant for other languages and other programming paradigms. As a result, feel free to implement the book's samples in your favorite language and share them with me. I'll be happy to add them to the book's website. If you have a technical question or a problem using the code examples, please email bookquestions@oreilly.com . This book is here to help you get your job done. In general, if example code is offered with this book, you may use it in your programs and documentation. You do not need to contact us for permission unless you're reproducing a significant portion of the code. For example, writing a program that uses several chunks of code from this book does not require permission. Selling or distributing examples from O'Reilly books does require permission. Answering a question by citing this book and quoting example code does not require permission. Incorporating a significant amount of example code from this book into your product's documentation does require permission. We appreciate, but generally do not require, attribution. An attribution usually includes the title, author, publisher, and ISBN. For example: ' Learning Domain-Driven Design by Vlad Khononov (O'Reilly). Copyright 2022 Vladislav Khononov, 978-1-098-10013-1.'

<!-- PDF_PAGE: 19 -->

# PDF p. 19

If you feel your use of code examples falls outside fair use or the permission given above, feel free to contact us at permissions@oreilly.com .

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 20 -->

# PDF p. 20

## O'Reilly Online Learning

| NOTE                                                                                                                                    |
|-----------------------------------------------------------------------------------------------------------------------------------------|
| For more than 40 years, O'Reilly Media has provided technology and business training, knowledge, and insight to help companies succeed. |

Our unique network of experts and innovators share their knowledge and expertise through books, articles, and our online learning platform. O'Reilly's online learning platform gives you on-demand access to live training courses, in-depth learning paths, interactive coding environments, and a vast collection of text and video from O'Reilly and 200+ other publishers. For more information, visit http://oreilly.com .

## [OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 21 -->

# PDF p. 21

## How to Contact Us

Please address comments and questions concerning this book to the publisher: O'Reilly Media, Inc. 1005 Gravenstein Highway North Sebastopol, CA 95472 800-998-9938 (in the United States or Canada) 707-829-0515 (international or local) 707-829-0104 (fax) We have a web page for this book, where we list errata, examples, and any additional information. You can access this page at https://oreil.ly/lddd . Email bookquestions@oreilly.com to comment or ask technical questions about this book. For news and information about our books and courses, visit http://oreilly.com . Find us on Facebook: http://facebook.com/oreilly Follow us on Twitter: http://twitter.com/oreillymedia Watch us on YouTube: http://youtube.com/oreillymedia

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 22 -->

# PDF p. 22

Acknowledgments
Originally, this book was titled “What Is Domain-Driven Design?” and was
published as a report in 2019. Learning Domain-Driven Design would not
have seen the light of day without the report, and I’m obliged to thank those
who made “What Is Domain-Driven Design?” possible: Chris Guzikowski,
Ryan Shaw, and Alicia Young.1
This book also wouldn’t have been possible without O’Reilly’s Content
Director and Diversity Talent Lead, Melissa Duffield, who championed the
project and made it happen. Thank you, Melissa, for all your help!
Jill Leonard was the book’s development editor, project manager, and head
coach. Jill’s role in this work cannot be overstated. Jill, thank you so much
for all your hard work and help! Extra thanks for keeping me motivated,
even when I considered changing my name and hiding in a foreign country.
A huge thanks to the production team for making the book not only writable
but readable: Kristen Brown, Audrey Doyle, Kate Dullea, Robert Romano,
and Katherine Tozer. For that matter, I want to thank the whole O’Reilly
team for the great work you do. It’s a dream come true to be working with
you!
Thanks to all the people I interviewed and consulted with: Zsofia Herendi,
Scott Hirleman, Trond Hjorteland, Mark Lisker, Chris Richardson, Vaughn
Vernon, and Ivan Zakrevsky. Thank you for your wisdom and for being
there when I needed help!
Special thanks to the team of reviewers who read through the early drafts
and helped me shape the final book: Julie Lerman, Ruth Malan, Diana
Montalion, Andrew Padilla, Rodion Promyshlennikov, Viktor Pshenitsyn,
Alexei Torunov, Nick Tune, Vasiliy Vasilyuk, and Rebecca Wirfs-Brock.
Your support, feedback, and critique helped immensely. Thank you!
I also want to thank Kenny Baas-Schwegler, Alberto Brandolini, Eric
Evans, Marco Heimeshoff, Paul Rayner, Mathias Verraes, and the rest of the

<!-- PDF_PAGE: 23 -->

# PDF p. 23

Evans, Marco Heimeshoff, Paul Rayner, Mathias Verraes, and the rest of the amazing domain-driven design community. You know who you are. You are my teachers and mentors. Thank you for sharing your knowledge on social media, blogs, and conferences! I'm most indebted to my dear wife, Vera, for always supporting me in my crazy projects and trying to guard me from things that could distract me from writing. I promise to finally declutter the basement. It is going to happen soon! Finally, I want to dedicate this book to our beloved Galina Ivanovna Tyumentseva, who supported me so much in this project and whom we sadly lost during the writing of this book. We will always remember you. #AdoptDontShop

1 Whenever I mention a group of people, the list is in alphabetical order by last name.

## [OceanofPDF.com](https://oceanofpdf.com/)
