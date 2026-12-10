# Front matter

<!-- PDF_PAGE: 1 -->

# PDF p. 1

<!-- Front cover or non-content page. -->

<!-- PDF_PAGE: 2 -->

# PDF p. 2

<!-- PDF_VISUAL: p0002-01 -->

Back-cover scope checklist, headed LEARN HOW TO BUILD BETTER UX IN SOFTWARE THAT WILL:
- Make an effective business case for user experience design as a crucial component of software product initiatives.
- Generate engaging and interactive experiences between consumers and businesses, or between businesspeople and their information systems.
- Account for the ways people work with, think about, and consume information.
- Establish a richer means of collaboration and communication.
- Reduce frustration by streamlining complex tasks and creating processes that are more intuitive.
- Distinguish products, services, and brands to gain a competitive advantage.
- Develop scalable systems that adapt to changing user needs and behaviors.

<!-- PDF_PAGE: 3 -->

# PDF p. 3

## Effective UI

<!-- PDF_PAGE: 4 -->

# PDF p. 4

<!-- Front cover or non-content page. -->

<!-- PDF_PAGE: 5 -->

# PDF p. 5

Effective UI

Jonathan Anderson, John McRee, Robb Wilson, 
and the EffectiveUI Team

Beijing ·  Cambridge ·  Farnham ·  Köln ·  Sebastopol ·  Taipei ·  Tokyo

<!-- PDF_PAGE: 6 -->

# PDF p. 6

Effective UI
by Jonathan Anderson, John McRee, Robb Wilson, and the EffectiveUI Team

Copyright © 2010 EffectiveUI. All rights reserved.
Printed in Canada.

Published by O’Reilly Media, Inc., 1005 Gravenstein Highway North, Sebastopol, CA 95472.

O’Reilly books may be purchased for educational, business, or sales promotional use. Online editions are 
also available for most titles (http://my.safaribooksonline.com). For more information, contact our corpo-
rate/institutional sales department: (800) 998-9938 or corporate@oreilly.com.

Editor: Steve Weiss
Development Editor: Jeff Riley
Production Editor: Rachel Monaghan
Copyeditor: Genevieve d’Entremont

Proofreader: Nancy Kotary
Indexer: Julie Hawks
Cover Designer: Karen Montgomery
Illustration and Interior Design: 
        The EffectiveUI Team

Printing History:

February 2010: First Edition.

The O’Reilly logo is a registered trademark of O’Reilly Media, Inc. Effective UI, the image of a rainbow 
lorikeet, and related trade dress are trademarks of O’Reilly Media, Inc.

Many of the designations used by manufacturers and sellers to distinguish their products are claimed as 
trademarks. Where those designations appear in this book, and O’Reilly Media, Inc. was aware of a trade-
mark claim, the designations have been printed in caps or initial caps.

While every precaution has been taken in the preparation of this book, the publisher and authors assume 
no responsibility for errors or omissions, or for damages resulting from the use of the information con-
tained herein.

ISBN: 978-0-596-15478-3
[F]

<!-- PDF_PAGE: 7 -->

# PDF p. 7

1

2

Preface

.

.

.

.

.

.

.

.

.

.

.

.

. .

.

.

.

.

.

Building an Effective UI

.

..

.

.

.

.

.

.

.

.

Understanding UX

What Good UX Accomplishes

Why Engagement and Good UX Matter

The Elements of Engaging UX

Redefining Two Fundamental Terms

Design

Development

Building the Case for Better UX

Why Now Is the Moment for UX

Motive

Means

Opportunity

Winning Support for Better UX

Stakeholders

Education

Quantifying the Business Value

Materializing and Proving the Concept

Other Strategies for Building Support

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.. . . .

.

.

.

.

.

.

.

.

.

.

.

.

.

.

ix

.

1

4

6

10

11

32

32

34

37

40

40

48

50

53

53

57

67

67

73

## Contents

| Effective Planning and Requirements . . .                                |   75 |
|--------------------------------------------------------------------------|------|
| Uncertainty and the Unknown                                              |   77 |
| The Humility of Unknowing                                                |   78 |
| The Weakness of Foresight and Planning                                   |   79 |
| Friction in a Complex and Peculiar System                                |   81 |
| Subjectivity and Change                                                  |   87 |
| Lessons from Uncertainty and the Unknown                                 |   89 |
| The Further You Are in the Project, the Wiser You Are                    |   89 |
| Start Development As Soon As Possible                                    |   90 |
| Written Functional Requirements and Specifications Are Inherently Flawed |   90 |
| Commitments to Scope Are Untenable                                       |   92 |
| Relish and Respect the Unexpected                                        |   92 |
| Intolerance of Uncertainty Is Intolerable                                |   93 |
| Effective Requirements                                                   |   94 |
| How Framework Requirements Are Built                                     |   97 |
| Reexamining the Three-Legged Stool                                       |   99 |
| Commitments You Can Live Up To                                           |  101 |
| Effective Process                                                        |  102 |
| Development Methodology                                                  |  103 |

<!-- PDF_PAGE: 8 -->

# PDF p. 8

| 4 Bringing Together a Team . . . . . . . . . . . . . The Project Leader   | . 113 116   | Who Should Be Involved in the Research   |                                                                  | 182     |
|---------------------------------------------------------------------------|-------------|------------------------------------------|------------------------------------------------------------------|---------|
| Relationship to the Product                                               | 116         | Finding                                  | Research Participants                                            | 184     |
| Relationship to the Stakeholders                                          | 117         |                                          | Determining the Research Sample Size                             | 185     |
| Relationship to the Project Team                                          | 119         |                                          | Making Recordings                                                | 188     |
| Who Should Be the Project Leader                                          | 119         |                                          | Research Through Speaking with Users                             | 190     |
| The Stakeholders                                                          | 121         |                                          | User Interviews                                                  | 190     |
| Securing Authority                                                        | 121         |                                          | Structured Interview Techniques                                  | 191     |
| Collaboration and Decision Making                                         | 124         |                                          | Research Through Direct Observation                              | 193     |
| The Characteristics of a Successful Project Team                          |             |                                          | Analyzing the Research Observations                              | 196     |
|                                                                           | 125         |                                          | Discovering Personas                                             | 196     |
| Getting Professional Help                                                 | 127         |                                          | Weaving User Stories                                             | 198 199 |
| Insourcing Versus Outsourcing                                             | 130         |                                          | Discovering User Priorities Guerilla User Research               | 200     |
| 5 Getting the Business Perspective . . . .                                | . 139       |                                          | Stakeholder Buy-in Through                                       |         |
| Defining Success                                                          | 141         | User                                     | Research                                                         | 202     |
| Creating a Project Mission Statement Determining Project Success Criteria | 142 144     | 7                                        | Initial Product Architecture . . . . . . . . . .                 | 205     |
| Exercising Restraint                                                      | 145         |                                          | The Initial Product Architecture Team                            | 208     |
| Applying the Pareto Principle                                             | 148         |                                          | Contextual Scenarios                                             | 210     |
| What Not to Restrain                                                      | 148         |                                          | Mapping High-Level Workflows                                     | 213     |
| Refocusing Product Objectives Omissions Aren't Permanent                  | 149 150     |                                          | Sketching Low-Fi Visual Representations of Requirements          | 215     |
| Describing the Product's Users                                            | 151         |                                          | Examining Key Features and Interactions                          | 216     |
| User Attributes                                                           | 152         |                                          | Setting a Style Vision                                           | 217     |
| Exercises to Identify Key User Attributes                                 | 153         |                                          | Developing Nomenclature                                          | 221     |
| Creating Business Requirements                                            | 160         |                                          | Technical Architecture                                           | 222     |
| Defining 'Requirement'                                                    | 161         |                                          | Getting a Lay of the Land Making Platform and Framework          | 223     |
| Requirements Stakeholder Buy-in                                           | 163         |                                          | Understanding Data Requirements                                  | 224     |
| Maintaining                                                               | 169         |                                          | Mapping Interactions with                                        |         |
| 6 Getting to Know the User . . . . . . . . . . . . .                      | . 171 173   | Other Systems                            | Finding Shortcuts Through Third-Party and Open Source Components | 225     |
| Valuing User Research Combating Pressure to Skip                          | 175         |                                          | Discovering Business Logic                                       | 228 229 |
| User Research Key Concepts in User Research                               | 177         |                                          | Software Architecture in Big Design                              |         |
|                                                                           |             |                                          | Up Front (BDUF)                                                  | 230     |
| Empathy                                                                   | 177         |                                          | Project Infrastructure Needs                                     | 232     |
| User Goals Versus Product Features Tasks                                  | and 178     |                                          | Code Source Control                                              | 232     |
| Qualitative Versus Quantitative Research Methods                          | 180         | Environments                             | Graphic Asset Management Testing Infrastructure and              | 233 234 |

<!-- PDF_PAGE: 9 -->

# PDF p. 9

| 8   | The Iterative Development Process . . .              |   235 |
|-----|------------------------------------------------------|-------|
|     | Regarding 'Process'                                  |   239 |
|     | Iterations and Feedback                              |   239 |
|     | The Scope of Iterations                              |   243 |
|     | Prioritizing the Subjects of Iterations              |   245 |
|     | Finishing Iterations with Something Complete         |   246 |
|     | Estimating Iterations                                |   247 |
|     | Basic Iterative Process                              |   248 |
|     | Mapping Progress and Feedback Across Multiple Cycles |   252 |
|     | Increasing the Amount of Feedback                    |   254 |
|     | Iteration in Sub-Ideal Project Approaches            |   256 |
|     | Strict Waterfall Process                             |   257 |
|     | Iteration in a Big Design Up Front (BDUF) Process    |   261 |

9	 Release and Post-Release

. .

Managing Expectations

The Alpha and Beta Releases

Receiving Orderly Feedback

Last-Minute Housekeeping

User Documentation

And Champagne Corks Fly…

Adoption

Post-Release

Review

Measurement and Tracking

Afterword

.

.. . . .

.

.

.

.

.

Index

. .

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

.

263

265

266

268

269

270

271

272

273

274

277

281

287

<!-- PDF_PAGE: 10 -->

# PDF p. 10

<!-- Front cover or non-content page. -->

<!-- PDF_PAGE: 11 -->

# PDF p. 11

## Preface

<!-- PDF_PAGE: 12 -->

# PDF p. 12

When the Internet first came online in 1969, it linked computer systems the size of two-car garages that had only a tiny fraction of the power of a modern smartphone. They were programmed and maintained by researchers and scientists, and performed functions that would be ludicrously rudimentary by today's standards. The complexity and size of these systems ensured that computers and software were pretty remote from the everyday lives and experiences of people. But as the power and sophistication of computing systems and software have grown, their proximity to our lives has increased to the point where software is integral to the daily home and work life experiences of most people.

The sophistication of software has grown tremendously while at the same time software is reaching a much less technical audience. This creates a nexus of tension around the user interface (UI); for sophisticated products to be fully useful, they must be easy to operate. At its heart, software is like any other tool; its purpose is to make people's lives and work easier, and to give people access to capabilities previously beyond their reach. This demands, of course, that the software itself not be beyond their reach.

It's taken a while for the standards of UI design and user experience (UX) quality to catch up with the advances in software capabilities and ubiquity. But the time for better UX has, at long last, finally come. When we began writing this book in early 2009, there was a noticeable increase in the attention to and awareness of the importance of UX in software. At the same time, though, there was a generally poor understanding of how to build UX-focused software products. Many large companies were struggling to build a UX competency from within and finding that UX requires far more than just graphic design and IT. Prestigious digital, interactive, and ad agencies were trying to get a foothold in the field but were failing with remarkable regularity. The promise of better UX and the benefits it confers was, and still is, harder to achieve than many companies expect.

This is why our publisher, O'Reilly Media, asked us to write this book. They noted the disparity between the growing expectations and demands for better UX and the poor success rate of companies trying to meet that demand. And so it's for the companies and people who recognize the importance of gaining competency in building better UX in software that we have written this book.

<!-- PDF_PAGE: 13 -->

# PDF p. 13

This is for product managers who need a risk-reducing roadmap, for tech-

nologists and designers who need guidance and advocacy, and for business-

people who need to understand and manage UX-focused initiatives.

O’Reilly is perhaps the best known and most respected provider of knowl-

edge resources created by and made for technology innovators. We’ve been

presenting at their Web 2.0 conferences for years, and our employees’ book-

shelves are filled with O’Reilly books. We’re thrilled to add a book to their

prestigious animal series. If you’re wondering what the rainbow lorikeet on

the cover has to do with effective UIs, it’s simple:

What does the dog say? Woof, woof! What does the cow say? Moo, moo! 
What does the rainbow lorikeet say? Ui, ui!

It’s a privilege to be participating in the present fast-growing trend of build-

ing better UX in software. EffectiveUI has been riding the UX trend as it has

grown from a small surge into a tidal wave. At a time when other companies

were focusing either on design or on engineering, we built our company

around the marriage of the two.

This is the most basic ingredient for good UX—the cooperation of design and

engineering that results in design-minded engineers and technically savvy

UX designers. We’ve also regarded UX as a new, highly advanced specialty,

very seriously and have endeavored to hire the best, most creative people

available in the industry. It’s thanks to these people and an early focus on

UX that we’ve been able to help a long list of clients succeed in their product

initiatives. They’ve also helped us stay ahead of the curve with the exciting

new things that are happening in the mobile, multitouch, and other emerg-

ing domains of software.

Everything we know about building software and delivering great UX has

come from the contributions of the people working here and the lessons

they’ve learned in approaching a lot of hard challenges over the past five

years. The subjects covered in this book span the dozens of professional

domains within EffectiveUI. The ideas we share in these pages are an aggre-

gation of the thoughts, experiences, and contributions of over a hundred

members of our staff. The process of writing this book was very much

like a very long journalistic assignment. We conducted countless hours

Preface 
  xi

<!-- PDF_PAGE: 14 -->

# PDF p. 14

of interviews, had numerous group and one-on-one discussions, and per-

formed a lot of research—all for the purpose of discovering what we as a

company, and as a group of individuals, collectively knew.

This book gives a snapshot of the best advice we found in investigating our

own approach over the period of about a year in 2009. But we work in a fast-

changing, cutting-edge field, so even as we were putting the final touches on

this book, many new ideas and concepts were being conceived and applied

in our work. Because this book covers a very broad subject, we provide only

a high-level overview of some very complex domains. You may want to learn

more about these domains, and to find resources on how to develop your

own expertise in those fields. So, to provide updates and link you to useful

resources, we’ve created a page on our website to complement this book:

http://effectiveui.com/book-resources/

We’ll also be posting updates on Twitter. Please follow us: @uitweet.

Two of us, Jonathan and Robb, also work as managing editors for UX

Magazine (http://uxmag.com). The magazine is a good source of current ideas

and information about the UX strategy, technology, and design.

Thanks and Acknowledgments

As we’ve said, this book represents the thoughts and contributions of over

a hundred people. We’re very grateful to have these people as our friends,

coworkers, teachers, and supporters. We’re also deeply grateful to O’Reilly

Media for giving us this opportunity and for toiling long and hard to help us

pull this off.

xii 
  Preface

<!-- PDF_PAGE: 15 -->

# PDF p. 15

## Thank You to Our Virtual Coauthor

The role of a project manager is a tough one-you're responsible for the results of a project, and at the same time you're entirely dependent on other people doing the majority of the work. Eileen Wilcox may not have written any of the words that went into this book, but without Eileen none of the words in this book would have been written. Eileen also conducted much of the early research and interviews that went into this book, and her thoughtful questions and follow ups ensured that the information captured was useful.

Just like software engineers and UX designers, writers need a balanced measure of stern pressure and reassuring supportiveness. And since this book arose from the ideas of so many people inside our company, the amount of coordination the writing effort required was enormous. Eileen provided that pressure, support, and coordination masterfully.

Eileen's ideas and contributions are everywhere in this book, so we consider her a virtual coauthor.

## Thank You to Our Friends at O'Reilly Media

Thanks first to Steve Weiss for coming up with the idea for this book, and for his confidence in us. Steve's enthusiasm and patient stewardship are the reasons this book exist. Thanks also to Marlowe Shaeffer for her vote of confidence, patience, and support.

Thank you to our development editor, Jeff Riley. Thank you, Jeff, for suffering to read some atrocious first drafts so our poor readers didn't have to. Thank you for making us much better writers, especially since we thought we were pretty good to begin with. Thank you also to Genevieve d'Entremont, Rachel Monaghan, and all of the other people who were just beginning to work with us even as this thank-you section was written.

<!-- PDF_PAGE: 16 -->

# PDF p. 16

## Thank You to Everyone at EffectiveUI

Everyone at EffectiveUI contributed to this book in some way. Some gave us a lot of information that's found all throughout these pages, and others gave us just one or two ideas that proved foundational. It's impossible to rank the degree to which people contributed, so we thank everyone in equal measures.

There were a number of people who spent a lot of their time-much of it after-hours and on weekends-helping with the content, graphics, and production of the book:

```
Chris Aron Jeremy Balzer Eddie Breidenbach Jason Bowers Greg Casey Lance Christmann Anthony Franco Jeremy Graston Catherine Horning Bobby Jamison Beth Koloski Joy Sykes Tony Walt
```

Since our people are our company, the best way to know the face of EffectiveUI is to know the faces of our staff. For this reason, we've included a portrait section at the back of this book to pay homage to our people. It's done in the style of a yearbook class page as a further tribute to Herff Jones, the yearbook company that let us use their product as an example in this book.

## Additional Thank-Yous

The following people outside of EffectiveUI helped us a great deal:

Catherine Anderson Truman Anderson Constantinos Demetriadis Tony Hillerson Gregg Peterson Alexandre Schleifer

<!-- PDF_PAGE: 17 -->

# PDF p. 17

Thanks to Our Partners

Thank you to our friends at Herff Jones and National Geographic for gener-

ously allowing us to use their projects as examples in this book.

Safari Books Online®

Safari Books Online is an on-demand digital library that lets

you easily search over 7,500 technology and creative refer-

ence books and videos to find the answers you need quickly.

With a subscription, you can read any page and watch any video from our

library online. Read books on your cell phone and mobile devices. Access

new titles before they are available for print, and get exclusive access to

manuscripts in development and post feedback for the authors. Copy and

paste code samples, organize your favorites, download chapters, bookmark

key sections, create notes, print out pages, and benefit from tons of other

time-saving features.

O’Reilly Media has uploaded this book to the Safari Books Online service. To

have full digital access to this book and others on similar topics from O’Reilly

and other publishers, sign up for free at http://my.safaribooksonline.com.

Preface 
  xv

<!-- PDF_PAGE: 18 -->

# PDF p. 18

<!-- Front cover or non-content page. -->
