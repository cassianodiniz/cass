# Front matter

<!-- PDF_PAGE: 1 -->

# PDF p. 1

Jenifer Tidwell, 
Charles Brewer &

Aynne Valencia

Third Edition

Designing 
Interfaces

Patterns for Effective Interaction Design

<!-- PDF_PAGE: 2 -->

# PDF p. 2

<!-- PDF_VISUAL: p0002-01 -->

Back-cover scope for mobile apps, web applications, and desktop software. The seven design subjects are: Understand your users before you start designing; Build your software's structure so it makes sense to users; Design components to help users complete tasks on any device; Learn how to promote wayfinding in your software; Place elements to guide users to information and functions; Learn how visual design can make or break product usability; Display complex data with artful visualizations. ISBN 978-1-492-05196-1.

<!-- PDF_PAGE: 3 -->

# PDF p. 3

Jenifer Tidwell, Charles Brewer,
and Aynne Valencia

Designing Interfaces
Patterns for Effective Interaction Design

THIRD EDITION

Boston
Farnham
Sebastopol
Tokyo
Beijing
Boston
Farnham
Sebastopol
Tokyo
Beijing

<!-- PDF_PAGE: 4 -->

# PDF p. 4

## Designing Interfaces

by Jenifer Tidwell, Charles Brewer, and Aynne Valencia

Copyright © 2020 Jenifer Tidwell, Charles Brewer, and Aynne Valencia. All rights reserved.

Printed in Canada.

Published by O'Reilly Media, Inc., 1005 Gravenstein Highway North, Sebastopol, CA 95472.

O'Reilly books may be purchased for educational, business, or sales promotional use. Online editions are also available for most titles ( http://oreilly.com ). For more information, contact our corporate/institutional sales department: 800-998-9938 or corporate@oreilly.com .

Acquisitions Editor:

Jennifer Pollock

Development Editor:

Angela Rufino

Production Editor:

Christopher Faucher

Copyeditor:

Octal Publishing, LLC

Proofreader:

Carol Keller

November 2005:

First Edition

January 2020:

December 2010:

Second Edition

Third Edition

## Revision History for the Third Edition

2019-12-18:

First Release

[See http://oreilly.com/catalog/errata.csp?isbn=9781492051961 for release details.](http://oreilly.com/catalog/errata.csp?isbn=9781492051961)

The O'Reilly logo is a registered trademark of O'Reilly Media, Inc. Designing Interfaces , the cover image, and related trade dress are trademarks of O'Reilly Media, Inc.

The views expressed in this work are those of the authors, and do not represent the publisher's views. While  the  publisher  and  the  authors  have  used  good  faith  efforts  to  ensure  that  the  information  and instructions contained in this work are accurate, the publisher and the authors disclaim all responsibility for errors or omissions, including without limitation responsibility for damages resulting from the use of or reliance on this work. Use of the information and instructions contained in this work is at your own risk. If any code samples or other technology this work contains or describes is subject to open source licenses  or  the  intellectual  property  rights  of  others,  it  is  your  responsibility  to  ensure  that  your  use thereof complies with such licenses and/or rights.

Indexer:

Interior Designer:

Ellen Troutman

Cover Designer:

David Futato

Illustrator:

Rebecca Demarest

Karen Montgomery

<!-- PDF_PAGE: 5 -->

# PDF p. 5

## Table of Contents

| Preface to the Third Edition. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | xi   |
|-----------------------------------------------------------------------------------------------------------------------------|------|
| 1. Designing for People. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . 1  |
| Context                                                                                                                     | 2    |
| Know Your Audience                                                                                                          | 2    |
| Interactions Are Conversations                                                                                              | 2    |
| Match Your Content and Functionality to Your Audience                                                                       | 3    |
| Skill Level                                                                                                                 | 4    |
| Goals: Your Interface Is Just a Means to Their Ends                                                                         | 6    |
| Ask Why                                                                                                                     | 6    |
| Design's Value: Solve the Right Problem, and Then Solve It Right                                                            | 6    |
| Research: Ways to Understand Context and Goals                                                                              | 8    |
| Direct Observation                                                                                                          | 9    |
| Case Studies                                                                                                                | 9    |
| Surveys                                                                                                                     | 9    |
| Personas                                                                                                                    | 10   |
| Design Research Is Not Marketing Research                                                                                   | 10   |
| The Patterns: Cognition and Behavior Related to Interface Design                                                            | 11   |
| Safe Exploration                                                                                                            | 12   |
| Instant Gratification                                                                                                       | 13   |
| Satisficing                                                                                                                 | 14   |
| Changes in Midstream                                                                                                        | 15   |
| Deferred Choices                                                                                                            | 16   |
| Incremental Construction                                                                                                    | 17   |

<!-- PDF_PAGE: 6 -->

# PDF p. 6

2.

| Habituation                                                                     | 18   |
|---------------------------------------------------------------------------------|------|
| Microbreaks                                                                     | 19   |
| Spatial Memory                                                                  | 20   |
| Prospective Memory                                                              | 21   |
| Streamlined Repetition                                                          | 23   |
| Keyboard Only                                                                   | 24   |
| Social Media, Social Proof, and Collaboration                                   | 25   |
| Conclusion                                                                      | 26   |
| Organizing the Content: Information Architecture and Application Structure. . . | . 27 |
| Purpose                                                                         | 28   |
| Definition                                                                      | 29   |
| Designing an Information Space for People                                       | 29   |
| Approach                                                                        | 29   |
| Separate Information from Presentation                                          | 30   |
| Mutually Exclusive, Collectively Exhaustive                                     | 31   |
| Ways to Organize and Categorize Content                                         | 32   |
| Alphabetical                                                                    | 32   |
| Number                                                                          | 32   |
| Time                                                                            | 32   |
| Location                                                                        | 33   |
| Hierarchy                                                                       | 33   |
| Category or Facet                                                               | 33   |
| Designing for Task and Workflow-Dominant Apps                                   | 33   |
| Make Frequently Used Items Visible                                              | 33   |
| 'Chunk Up' Jobs into a Sequence of Steps                                        | 34   |
| Multiple Channels and Screen Sizes Are Today's Reality                          | 34   |
| Display Your Information as Cards                                               | 34   |
| Designing a System of Screen Types                                              | 35   |
| Overview: Show a List or Grid of Things or Options                              | 36   |
| Focus: Show One Single Thing                                                    | 37   |
| Make: Provide Tools to Create a Thing                                           | 38   |
| Do: Facilitate a Single Task                                                    | 38   |
| The Patterns                                                                    | 39   |
| Feature, Search, and Browse                                                     | 39   |
| Mobile Direct Access                                                            | 51   |
| Streams and Feeds                                                               | 53   |
| Media Browser                                                                   | 67   |

<!-- PDF_PAGE: 7 -->

# PDF p. 7

Dashboard                                                                                                                     78
Canvas Plus Palette                                                                                                      82
Wizard                                                                                                                            86
Settings Editor                                                                                                              90
Alternative Views                                                                                                         97
Many Workspaces                                                                                                      105
Help Systems                                                                                                               110
Tags                                                                                                                               120
Conclusion                                                                                                                      127

3. Getting Around: Navigation, Signposts, and Wayfinding. . . . . . . . . . . . . . . . . . . . . . . .  129
Understanding the Information and Task Space                                                      130
Signposts                                                                                                                         130
Wayfinding                                                                                                                      130
Navigation                                                                                                                       131
Global Navigation                                                                                                      131
Utility Navigation                                                                                                       132
Associative and Inline Navigation                                                                           132
Related Content                                                                                                          132
Tags                                                                                                                               132
Social                                                                                                                            133
Design Considerations                                                                                                  133
Separate the Navigation Design from the Visual Design                                      133
Cognitive Load                                                                                                           133
Keep Distances Short                                                                                                 134
Navigational Models                                                                                                      135
Hub and Spoke                                                                                                           136
Fully Connected                                                                                                         137
Multilevel or Tree                                                                                                       138
Step by Step                                                                                                                 139
Pyramid                                                                                                                       140
Flat Navigation                                                                                                            141
The Patterns                                                                                                                    142
Clear Entry Points                                                                                                      143
Menu Page                                                                                                                   148
Pyramid                                                                                                                       155
Modal Panel                                                                                                                158
Deep Links                                                                                                                  165

Table of Contents 
| 
v

<!-- PDF_PAGE: 8 -->

# PDF p. 8

Escape Hatch                                                                                                               171
Fat Menus                                                                                                                    174
Sitemap Footer                                                                                                            179
Sign-In Tools                                                                                                               185
Progress Indicator                                                                                                      189
Breadcrumbs                                                                                                               193
Annotated Scroll Bar                                                                                                 199
Animated Transition                                                                                                  202
Conclusion                                                                                                                      208

4. Layout of Screen Elements. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  209
The Basics of Layout                                                                                                      209
Visual Hierarchy                                                                                                         209
What Makes Things Look Important?                                                                    211
Four Important Gestalt Principles                                                                           217
Visual Flow                                                                                                                  220
Using Dynamic Displays                                                                                           223
Responsive Enabling                                                                                                  224
Progressive Disclosure                                                                                               224
UI Regions                                                                                                                   225
The Patterns                                                                                                                    226
Visual Framework                                                                                                      228
Center Stage                                                                                                                231
Grid of Equals                                                                                                             235
Titled Sections                                                                                                             238
Module Tabs                                                                                                                242
Accordion                                                                                                                    245
Collapsible Panels                                                                                                       249
Movable Panels                                                                                                           252

5. Visual Style and Aesthetics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  255
The Basics of Visual Design                                                                                         256
Visual Hierarchy                                                                                                         258
Composition                                                                                                               258
Color                                                                                                                            258
Typography                                                                                                                 265
Readability                                                                                                                   273
Evoking a Feeling                                                                                                       274

vi 
| 
Table of Contents

<!-- PDF_PAGE: 9 -->

# PDF p. 9

6.

7.

| Images                                                                                   | 278   |
|------------------------------------------------------------------------------------------|-------|
| Visual Design for Enterprise Applications                                                | 281   |
| Accessibility                                                                            | 282   |
| Ranges of Visual Styles                                                                  | 282   |
| Skeuomorphic                                                                             | 282   |
| Illustrated                                                                              | 285   |
| Flat Design                                                                              | 287   |
| Minimalistic                                                                             | 290   |
| Adaptive/Parametric                                                                      | 292   |
| Conclusion                                                                               | 294   |
| Mobile Interfaces. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . 295 |
| The Challenges and Opportunities of Mobile Design                                        | 296   |
| Tiny Screen Sizes                                                                        | 296   |
| Variable Screen Widths                                                                   | 296   |
| Touch Screens                                                                            | 297   |
| Difficulty of Typing Text                                                                | 297   |
| Challenging Physical Environments                                                        | 297   |
| Location Awareness                                                                       | 298   |
| Social Influences and Limited Attention                                                  | 298   |
| How to Approach a Mobile Design                                                          | 298   |
| Some Worthy Examples                                                                     | 301   |
| The Patterns                                                                             | 305   |
| Vertical Stack                                                                           | 306   |
| Filmstrip                                                                                | 310   |
| Touch Tools                                                                              | 313   |
| Bottom Navigation                                                                        | 316   |
| Collections and Cards                                                                    | 318   |
| Infinite List                                                                            | 322   |
| Generous Borders                                                                         | 325   |
| Loading or Progress Indicators                                                           | 328   |
| Richly Connected Apps                                                                    | 331   |
| Make It Mobile                                                                           | 334   |
| Lists of Things. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 335   |
| Use Cases for Lists                                                                      | 335   |
| Back to Information Architecture                                                         | 336   |
| What Are You Trying to Show?                                                             | 338   |

<!-- PDF_PAGE: 10 -->

# PDF p. 10

8.

| The Patterns                                                      |   340 |
|-------------------------------------------------------------------|-------|
| Two-Panel Selector or Split View                                  |   341 |
| One-Window Drilldown                                              |   346 |
| List Inlay                                                        |   349 |
| Cards                                                             |   353 |
| Thumbnail Grid                                                    |   356 |
| Carousel                                                          |   361 |
| Pagination                                                        |   365 |
| Jump to Item                                                      |   368 |
| Alpha/Numeric Scroller                                            |   370 |
| New-Item Row                                                      |   372 |
| Lists Abound                                                      |   374 |
| Doing Things: Actions and Commands. . . . . . . . . . . . . . . . |   375 |
| Tap, Swipe, and Pinch                                             |   377 |
| Rotate and Shake                                                  |   377 |
| Buttons                                                           |   377 |
| Menu Bars                                                         |   378 |
| Pop-Up Menus                                                      |   378 |
| Drop-Down Menus                                                   |   378 |
| Toolbars                                                          |   378 |
| Links                                                             |   378 |
| Action Panels                                                     |   379 |
| Hover Tools                                                       |   379 |
| Single-Clicking Versus Double-Clicking Items                      |   379 |
| Keyboard Actions                                                  |   380 |
| Shortcuts                                                         |   380 |
| Tab Order                                                         |   380 |
| Drag-and-Drop                                                     |   380 |
| Typed Commands                                                    |   381 |
| Affordance                                                        |   381 |
| Direct Manipulation of Objects                                    |   382 |
| The Patterns                                                      |   383 |
| Button Groups                                                     |   384 |
| Hover or Pop-Up Tools                                             |   387 |
| Action Panel                                                      |   390 |
| Prominent 'Done' Button or Assumed Next Step                      |   396 |
| Smart Menu Items                                                  |   402 |

<!-- PDF_PAGE: 11 -->

# PDF p. 11

9.

10.

| Preview                                                                                                                   | 404   |
|---------------------------------------------------------------------------------------------------------------------------|-------|
| Spinners and Loading Indicators                                                                                           | 409   |
| Cancelability                                                                                                             | 415   |
| Multilevel Undo                                                                                                           | 418   |
| Command History                                                                                                           | 422   |
| Macros                                                                                                                    | 425   |
| Conclusion                                                                                                                | 432   |
| Showing Complex Data. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 433 |
| The Basics of Information Graphics                                                                                        | 433   |
| Organizational Models: How Is This Data Organized?                                                                        | 434   |
| Preattentive Variables: What's Related to What?                                                                           | 435   |
| Navigation and Browsing: How Can I Explore This Data?                                                                     | 439   |
| Sorting and Rearranging: Can I Rearrange This Data to See It Differently?                                                 | 441   |
| Searching and Filtering: How Can I See Only the Data That I Need?                                                         | 443   |
| The Actual Data: What Are the Specific Data Values?                                                                       | 445   |
| The Patterns                                                                                                              | 446   |
| Datatips                                                                                                                  | 447   |
| Data Spotlight                                                                                                            | 452   |
| Dynamic Queries                                                                                                           | 455   |
| Data Brushing                                                                                                             | 459   |
| Multi-Y Graph                                                                                                             | 462   |
| Small Multiples                                                                                                           | 465   |
| The Power of Data Visualization                                                                                           | 469   |
| Getting Input from Users: Forms and Controls. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .               | 471   |
| The Basics of Form Design                                                                                                 | 472   |
| Form Design Continues to Evolve                                                                                           | 474   |
| Further Reading                                                                                                           | 475   |
| The Patterns                                                                                                              | 476   |
| Forgiving Format                                                                                                          | 477   |
| Structured Format                                                                                                         | 482   |
| Fill-in-the-Blanks                                                                                                        | 485   |
| Input Hints                                                                                                               | 489   |
| Input Prompt                                                                                                              | 494   |
| Password Strength Meter                                                                                                   | 497   |
| Autocompletion                                                                                                            | 502   |
| Drop-down Chooser                                                                                                         | 510   |

<!-- PDF_PAGE: 12 -->

# PDF p. 12

List Builder                                                                                                                  516
Good Defaults and Smart Prefills                                                                            519
Error Messages                                                                                                           524
Conclusion                                                                                                                      531

11. User Interface Systems and Atomic Design. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  533
UI Systems                                                                                                                      534
An Example Component-Based UI System: Microsoft’s Fluent                          534
Atomic Design: A Way of Designing Systems                                                           538
Overview                                                                                                                     539
The Atomic Design Hierarchy                                                                                 540
UI Frameworks                                                                                                              541
Overview                                                                                                                     542
Benefits                                                                                                                        542
The Rise of UI Frameworks                                                                                      543
A Look at Selected UI Frameworks                                                                         543
Conclusion                                                                                                                      556

12. Beyond and Behind the Screen. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  557
The Ingredients: Smart Systems                                                                                  558
Connected Devices                                                                                                     558
Anticipatory Systems                                                                                                 559
Assistive Systems                                                                                                        559
Natural User Interfaces                                                                                              559
Conclusion                                                                                                                      559

Index. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  561

x 
| 
Table of Contents

<!-- PDF_PAGE: 13 -->

# PDF p. 13

## Preface to the Third Edition

'The more things change, the more they stay the same. '

We're approaching the 15-year anniversary of the original publication of this book, Designing Interfaces . And it's been 10 years since the second edition. It's worth looking at what's changed and what hasn't, and what it means for interface design and people who interact with software.

Since then, the big change is that technology and software accelerated their growth and spread in an ever-increasing way. This trend is not stopping. Today, we interact with software in almost every aspect of our daily lives; for work, leisure, communicating, shopping, learning, and more. The list of devices and things with software smarts and internet connectivity is exploding: cars, smart speakers, televisions, toys, watches, homes. Screen sizes and types vary, and an explosion of interfaces that are primarily gesture or voice are found in consumer products. Globally, more than half the population  of  the  planet  now  accesses  the  internet.  Finally,  software  is  becoming  more powerful, more analytical, more predictive, more able to offer smarter insights and operate more independently. In a phrase, it's becoming more like us.

Interface design, like everything else, changes to keep up with the changing times. A third edition that tries to be the comprehensive design guide for all the possible interfaces in this increasing complexity would be enormous and never finished.

## Why We Wrote This Book

When the opportunity  arose  to  create  the  third  edition  of Designing  Interfaces ,  we were excited for a number of reasons. First, we couldn't help but be impressed that we have seen this  title  regularly  on  our  colleagues'  desks  and  shelves  over  the  years,  a constant companion. Indeed, Designing Interfaces has been a lasting source of information and inspiration for many designers for a decade and a half. It's a privilege to have a hand in updating this stalwart text.

<!-- PDF_PAGE: 14 -->

# PDF p. 14

The timing was right, too. The speed of change in technology and our digital lives has increased dramatically. Design is undergoing rapid change, as well. Designing Interfaces needed to be updated. That meant a twin opportunity of bringing forward what makes this book special and then sharpening and freshening the focus of the book.

The vision we said 'Yes!' to is this: we see the need for a new guidebook to design. It would help make sense of this new state of software design. We wanted to write a guidebook that would have broad appeal, one that would be kept on hand by designers and teams of all stripes, from novice to seasoned. Although it's no longer possible for a single tome to be a guide to all emerging digital channels and specializations, we still wanted a guidebook that would speak to the 'home base' of interaction design as we  understand  it  today.  For  this  reason,  we  decided  to  focus  this  third  edition  on screen-based interaction design for web and mobile. What we removed is outlined in just a moment. Finally, we wanted to write a guidebook that offers a unique point of view. What makes Designing Interfaces unique and relevant is obviously its design patterns. We added some patterns of our own, specifically those aspects of human cognition and behavior that influence our design work. We hope we have a guidebook that brings design patterns to a new audience.

## Design Patterns Remain Relevant

We asked ourselves, 'How is design and Designing Interfaces relevant?' The answer is the  design  patterns.  Design  pattern  s  come  from  the  ways  people  perceive  and  use software. Human senses and psychology don't change, and these patterns work with these, not against them. The patterns are evergreen also because they are based on the tasks-big and small-that people want to do with software. People will always want to use  screens  to  search  for  things;  enter  data;  create,  control,  or  manipulate  digital objects; manage money and payments; and send and receive information, messages, and files to other people. Design patterns form the building blocks for UIs for any screen.  What's  more,  thinking  in  patterns  and  looking  for  emergent  ones  is  very much in line with how software and interaction design is carried out today.

## Software Is Systems Now

Now more than ever, designers, entrepreneurs and developers, and companies have an effective toolset to design and build great software.

The design and software world has evolved into a systems, components, and modules approach. Starting from scratch to design or code something entirely new is not the norm anymore. There are numerous user interface (UI) toolkits and frameworks that allow  you  to  create  screen-based  interfaces  that  work  across  many  screen  sizes quickly. These component libraries should be regarded as a way to rapidly get to a solid base. They are not a ceiling for design innovation: they are the floor.

<!-- PDF_PAGE: 15 -->

# PDF p. 15

The services and middleware that power software are increasingly an integration of
separately owned and operated services, as well. Why develop your own registration
system when you can sign up with Google, Facebook, and others? Why develop your
own analytics and report-building software when you can integrate your choice of
robust, customizable business intelligence platforms? Why host your own mobile
platform when you have Amazon Web Services? The same is true for all of your HR
processes, all of your IT infrastructure. We increasingly assemble, rather than create
de novo.

Focus: Screen-Based, Web, and Mobile

We chose to focus on screen-based design for the web and mobile devices because
that is the majority of what’s out there today. Screens are not going away. There will
be more screens. In fact, the complexity of what we need to show on these screens is
increasing. This will test our skills as designers and builders even more. We’ll always
need people to design these interfaces.

We reworked the visual design and interaction design chapters to focus on the foun‐
dational theories and practices that drive great design. The rest of the book is the dis‐
cussion of the patterns and how they can be applied.

We’ve updated the patterns and examples and provided explanations that show how
they are relevant today.

What’s Not in This Edition

We deliberately did not go into a number of newly emerged and still-emerging areas.
Not because they’re unimportant; rather, it’s because they have their own still-
evolving patterns and present special design challenges. Already they represent dis‐
tinct domains of design. Design books that focus on these unique new fields are here
now. To go into the specifics of these areas, look for a design book that specializes in
that domain.

Voice

We talk to our phones, our cars, and our smart music speakers at home to make soft‐
ware work for us. We have conversations with the machine. To find out more about
designing for voice, we recommend Designing Voice User Interfaces: Principles of Con‐
versational Experiences by Cathy Pearl (O’Reilly, 2017).

Social media

Social media has evolved beyond being a way for friends and family to stay connec‐
ted. It is a communication, discussion, and interaction layer that is present in almost
all software. It has revolutionized business communication and productivity. For

Preface to the Third Edition 
| 
xiii

<!-- PDF_PAGE: 16 -->

# PDF p. 16

more on this, see Designing Social Interfaces: Principles, Patterns, and Practices for
Improving the User Experience by Christian Crumlish and Erin Malone (O’Reilly,
2015).

Streaming digital television

What we call television is now streaming digital video for entertainment on the
screen or device of our choice. The interfaces for this are evolving beyond searching
and browsing. TV is an app now, too, with access to all the features and power of our
devices. You can read more on this in Designing Multi-Device Experiences: An Ecosys‐
tem Approach to User Experiences across Devices by Michal Levin (O’Reilly, 2014).

Augmented reality/virtual reality/mixed reality

Interface and software are becoming a layer on top of the physical world or a fully
immersive world of its own. Goggles, glasses, and other devices are allowing us to
mix the digital world in with what we see in front of us. To learn more, read Creating
Augmented and Virtual Realities: Theory and Practice for Next-Generation Spatial
Computing by Erin Pangilinan et al. (O’Reilly, 2019).

Chatbots and conversational design

Software assistants that seem to be human now talk to us every day via voice, messag‐
ing, and chat. These chatbots understand and respond to a conversation in a highly
natural-seeming way. Powered by software that recognizes patterns in data and
speech, and then learning and improving, chatbots are able to take over the handling
of simple information requests and carrying out basic tasks for almost any business
or situation. To achieve this capability, designers must create the source data domain
and the conversation frameworks and scenarios that make the chatbot learn and
become useful. To learn more about designing bots and conversations, check out
Designing Bots by Amir Shevat (O’Reilly, 2017).

Natural user interfaces—gesture-based interfaces (beyond touch)

This evolving area of design focuses on using the body to interact with technology.
Interfaces that you can touch, hold, squeeze or wave at; experiences that you can trig‐
ger by the movement of the hands, feet, or by moving around in space.

Who This Book Is For

We hope Designing Interfaces reaches current and new audiences. We created it to be
of interest and value to many different people. It’s for design beginners, mid-career
practitioners and managers, seasoned professionals, and executives. It’s for people
who want to learn, to get a refresher, and to get inspiration and a new point of view.
It’s for teams, classes, and individuals. It’s for interaction designers, information

xiv 
| 
Preface to the Third Edition

<!-- PDF_PAGE: 17 -->

# PDF p. 17

architects, product designers, UX/UI designers, product managers, developers, QA
engineers, strategists, managers, leaders, consultants, teachers, students, and anyone
who is interested in designing better software.

How This Book Is Organized

This book now has 12 chapters—some new, some substantially updated. The chapters
themselves mostly follow a standard two-part structure.

Introduction and Design Discussion

The first half of each chapter is focused on introducing the topic and then expanding
on it. This includes a discussion of the theory and practice of design as it relates to
the chapter topic. Design principles, guidelines, and recommended best practices are
reviewed. This sets the context for the second half of the chapter.

The Patterns

The patterns are concrete bundles of components and functions that help make soft‐
ware more usable and more useful. The second half of each chapter is dedicated to a
selection of software design patterns. The selection is not an exhaustive list. There are
many more out there. Each pattern is broken down into the following structure:

What

A definition of the design pattern.

Use when

This section covers the likely scenarios for use. The context for using the pattern is
explained, along with any special considerations or exceptions.

Why

This section analyzes the purpose and benefits of the design pattern. This includes
who might benefit and what kind of benefits can be intended or expected.

How

This section speaks most closely to the design of the pattern itself and the means of
implementing it. What you should do to use the pattern well and when it is effective
are outlined.

Preface to the Third Edition 
| 
xv

<!-- PDF_PAGE: 18 -->

# PDF p. 18

Examples

This last section provides a series of screenshots from different web and mobile prop‐
erties that illustrate the selected pattern. Each example is described and analyzed.

Conclusion

We believe more people than ever are designing and building software. The tools are
there. We want a guidebook for this new state of software design that makes it easy to
understand and easy to implement. We wanted to write the handbook for web and
mobile screen design that we would like to have at hand on our desks, a guide to give
early-career designers, and a reference for product managers, engineers, and execu‐
tive management. We hope that it becomes a useful reference that gives a common
vocabulary for designing interfaces.

We see that consumer software experiences are an ever-present part of our lives now.
We’re spending more time than ever using software interfaces. They should make life
easier, not more difficult.

Although new modes, devices, and formats are rapidly emerging, screens are with us
now and will be with us for a long time. We will be typing, tapping, and touching
screens to get jobs done and to entertain ourselves, to find something, to buy some‐
thing, and learn something. We hope the principles and examples in this book will
give you the knowledge and confidence to use these proven patterns to create great
products and services, great design, and great experiences for everyone.

— Jenifer Tidwell, Charlie Brewer, and Aynne Valencia

Conventions Used in This Book

The following typographical conventions are used in this book:

Italic
Indicates pattern names, new terms, URLs, email addresses, filenames, and file
extensions.

Constant width
Used for program listings, as well as within paragraphs to refer to program ele‐
ments such as variable or function names, databases, data types, environment
variables, statements, and keywords.

xvi 
| 
Preface to the Third Edition

<!-- PDF_PAGE: 19 -->

# PDF p. 19

O’Reilly Online Learning

For more than 40 years, O’Reilly Media has provided technol‐
ogy and business training, knowledge, and insight to help
companies succeed.

Our unique network of experts and innovators share their knowledge and expertise
through books, articles, conferences, and our online learning platform. O’Reilly’s
online learning platform gives you on-demand access to live training courses, in-
depth learning paths, interactive coding environments, and a vast collection of text
and video from O’Reilly and 200+ other publishers. For more information, please
visit http://oreilly.com.

How to Contact Us

Please address comments and questions concerning this book to the publisher:

O’Reilly Media, Inc.
1005 Gravenstein Highway North
Sebastopol, CA 95472
800-998-9938 (in the United States or Canada)
707-829-0515 (international or local)
707-829-0104 (fax)

We have a web page for this book, where we list errata, examples, and any additional
information. You can access this page at https://oreil.ly/designing-interfaces-3e.

Email bookquestions@oreilly.com to comment or ask technical questions about this
book.

For more information about our books, courses, conferences, and news, see our web‐
site at http://www.oreilly.com.

Find us on Facebook: http://facebook.com/oreilly

Follow us on Twitter: http://twitter.com/oreillymedia

Watch us on YouTube: http://www.youtube.com/oreillymedia

Acknowledgments

We would like to thank our technical reviewers, Erin Malone, Kate Rutter, Frances
Close, Christy Ennis Kloote, Matthew Russell, and George K. Abraham.

Thank you to Christian Crumlish, for connecting us to this opportunity.

Preface to the Third Edition 
| 
xvii

<!-- PDF_PAGE: 20 -->

# PDF p. 20

And a big thank you to Angela Rufino and Jennifer Pollock from O’Reilly.

Aynne Valencia: I would like to acknowledge the stellar faculty of IxD@CCA, and the
students I have had at SFSU, CCA, and GA over the years: you are a constant source
of inspiration and give me abundant hope for the future. And mostly, I thank my hus‐
band, Don Brooks, for being my travel partner and for always defaulting to yes.

Charlie Brewer: I would like to thank the following people: the people at O’Reilly, for
the chance to try something new professionally; the product team at SpaceIQ, for
schedule flexibility; and especially my family and friends who have encouraged me in
this effort.

xviii 
| 
Preface to the Third Edition
