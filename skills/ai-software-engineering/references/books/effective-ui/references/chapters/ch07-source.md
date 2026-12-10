# Initial Product Architecture

<!-- PDF_PAGE: 223 -->

# PDF p. 223

## Chapter 7 Initial Product Architecture

<!-- PDF_VISUAL: p0223-01 -->

Chapter-opening sketch of an early page layout. Readable element Add Content appears near the top, above pencil-sketched content blocks, a large placeholder image, and repeated sidebar items.

[Original crop no Drive](https://drive.google.com/file/d/1vay85WyiD-Na9LgAu6nRDoy9ttNFUNKp/view?usp=drivesdk) `Imagens/effective-ui/p0223-01.png`

<!-- PDF_PAGE: 224 -->

# PDF p. 224

In preceding chapters, we’ve argued against big upfront planning and

design efforts, using bridge-building as a counterexample. So you might find it

puzzling that we’re now presenting you with a chapter titled “Initial Product

Architecture.” What is architecture, after all, but a large upfront design effort

aimed at solving all of the design problems before construction begins?

UX and software professionals have needed to rely on analogies to other

fields to convey an understanding of their fields. Software development is

often compared to major design and engineering undertakings like building

architecture and bridge design because the comparison is actually apt in a

number of ways. The problem with the comparison isn’t that it’s completely

incorrect; the problem is that it isn’t completely correct, but people neverthe-

less swallow the analogy whole. The ways that the field of software develop-

ment differs are subtle yet fundamental, but the differences are too often

overlooked when considering the similarities.

So the practice of calling these stages “architecture” and calling the profession-

als involved “architects” descends from the similarities, and you just need to

keep the differences in mind. It’s also a practice that has been in place for a

while and predates EffectiveUI, so we’re inclined to defer to tradition.

Through the business planning and user research stages, you created the

framework requirements: the constraints around the problem that arise

from the user’s and business’s perspectives. The task of continuing to refine

the understanding of the problem and narrow the constraints continues in

initial product architecture. It is, in fact, the fundamental task of the entire

process of building software.

No matter how much planning you’ve done, you must always recognize that

more of the unknown lies ahead of you throughout the entire course of the

project. The scope and magnitude of that unknown diminishes as the project

206 
  Chapter 7: Initial Product Architecture

<!-- PDF_PAGE: 225 -->

# PDF p. 225

progresses because you continually improve your understanding of the problem

and its solution through ongoing exploration and development. The error in the

waterfall methodology is in supposing that the exploration of the problem and

design of its solution end after the first big design phase. In reality, they don’t end

until you decide to slap a “v1.0” sticker on the product and call it a day.

So while initial product architecture is a recognizably discrete stage in

software development, it is neither the beginning nor the end of the design

process. It is the first big effort on the part of professional UX and techni-

cal architects to elaborate on the framework requirements—to build on the

results of business planning and user research to develop a richer under-

standing of the problem and to begin to frame out its solution.

What makes the initial product architecture stage distinct from the rest of

the project is that one of its goals is to provide stable answers to the big ques-

tions that would be difficult to reverse course on later in the project. To lean

on the architecture analogy, these would be questions like:

•	
Are we building a garage, apartment building, or skyscraper? In software,

scale and ambition are important to define early.

•	
Are we building on a floodplain, mountainside, or a swamp? The platform

context in which a product exists determines what’s possible and how hard it

will be.

•	
Are there existing structures nearby that we’ll need to consider or connect

to, and will they need to be rebuilt to meet our needs? If so, how will that

rebuilding affect existing tenants of those structures? The need to rely on

and respect neighboring and dependent resources can be the single largest

constraint and risk factor in building a product.

•	
How will all of the major components come together to form a single,

stable structure? It’s important to understand how the various high-level

components of the system will come together, and to find ways of simplifying

the process by relying on existing components, much in the way buildings are

often constructed using components that are prefabricated off the build site.

•	
How will people use and move through the spaces we create? In software, an

early understanding of the basic workflow and the high-level organization of

data and interactions helps organize and focus design efforts.

•	
What kind of building materials should be used to meet the structural

requirements? The choice of which software engineering languages and

frameworks to use should be determined by what best serves the product’s

requirements.

Initial Product Architecture﻿ 
  207

<!-- PDF_PAGE: 226 -->

# PDF p. 226

•	
Will the external facade have a modern, art deco, gothic, or Roman-

influenced style? In software, broad style guidelines can be set early that set

the tone for future visual design on the product, ensuring everyone shares the

same understanding of the stylistic “mood” of the product.

•	
Does the design demonstrate strength and integrity on paper and against

a range of theoretic tests and stressors? Software architecture is an

opportunity to continue exploring the problem and trying to identify weak

spots and risks ahead of time so they can be bolstered, worked around, or

otherwise accounted for.

The answers to these questions become part of an enriched, deeper under-

standing of the product’s requirements. They provide further understanding

of the problem and narrower constraints for the solution, and they begin to

suggest solutions to the biggest questions. The initial product architecture

stage won’t answer all of the questions—just the big ones that need to be sta-

ble and certain. This restraint ensures product design solutions can be deter-

mined later during the development stage when the team is in the best posi-

tion to make the right decisions. But it will provide a more refined framework

for all of the remaining questions to be answered in their own time.

The Initial Product Architecture Team

Two types of software architects should be involved in the initial product

architecture:

• 
UX architects, who deal principally in design, interaction, and workflow issues

• 
Technical architects, who plan the technical underpinnings of the product

We’ve far passed the line where you can hope to do any of the work yourself

without the aid of professionals. There are software tools that can help you

create seemingly passable interface wireframes or to make system, data, and

flow diagrams. But the real work of software architecture requires special-

ized experience, creativity, and training. The software tools are useful in

documenting ideas but do nothing to turn a novice into a pro.

It’s crucial that the UX and technical architecture professionals are properly

specialized. Experience preparing graphical interface designs does not in

itself qualify a person to be a UX architect, nor is a usability expert necessar-

ily a UX architect. The discipline of UX architecture involves a range of expe-

rience and skills, including the following, among many others:

208 
  Chapter 7: Initial Product Architecture

<!-- PDF_PAGE: 227 -->

# PDF p. 227

•	
Usability

•	
Information architecture

•	
Graphic design

•	
Interaction design

•	
Human factors engineering

•	
Business process analysis

•	
Psychology

•	
Client or stakeholder management

•	
Deep exposure to software engineering practices and constraints

Good UX architects are rare and highly sought-after, but the value of their

contributions when contrasted with nonspecialists or nonprofessionals can-

not be overestimated.

Similarly, someone with experience writing software code isn’t necessarily

qualified to be a technical architect, nor is technical architecture experience on

one software platform necessarily an indication of qualification to be a techni-

cal architect on another platform. Every software platform has its own abun-

dance of idiosyncrasies and a wide array of available libraries and components

with which only experience can acquaint a person. And writing the code for the

components of a product doesn’t require the same skills as figuring out what

components in what configurations will be necessary. Experience as a technical

architect maintaining an existing product doesn’t necessarily qualify a person

to build the technical architecture for a new product from scratch. Poor deci-

sion making in technical architecture has profound and disabling ripple effects

through the whole project, so working with a specialized professional will save

you from a tremendous number of headaches and potential catastrophes.

Your role as project leader during the initial product architecture stage is

also very important. Though you’re not doing the substantive work of this

stage, your role is, as always, to keep the project on the rails. Ensure that the

UX and technical architects strongly understand the project mission, suc-

cess criteria, and existing framework requirements. You must also enforce

respect for the primacy of user needs. It might also fall to you to ensure

that the UX and technical architects are exercising proper restraint. They

shouldn’t attempt to define more of the solution than is required at this

stage, and they shouldn’t allow the perfect to be the enemy of the good.

The Initial Product Architecture Team 
  209

<!-- PDF_PAGE: 228 -->

# PDF p. 228

Since stakeholders and users generally aren’t available during this stage, you

also serve as the ambassador of their interests. If it becomes necessary to con-

sult stakeholders on certain key questions, you’ll need to ensure this is done

in the best way possible. Every contact with stakeholders needs to be viewed

as an opportunity to improve their buy-in and maintain their expectations.

Professional UX architects should be adept in the role of acting as a liaison

between the project team and stakeholders, but since you’re ultimately account-

able, you should control the situation. If you involve stakeholders in initial prod-

uct architecture questions, you’ll need to educate them about the purpose and

limitations of the initial product architecture stage and make sure their input is

properly restrained and consistent with the existing framework requirements.

We will assume that you will be employing professionals in the UX and technical

architect roles. Our goal in this chapter is to provide you with an understanding

of what goes into UX and technical architecture, to help you better supervise,

interpret, and communicate the value, process, and results of this stage.

UX Architecture

UX architecture sheds greater light on the problem, further refines the

framework requirements, and defines solutions to the pivotal problems. UX

architects do this by looking at the problem through a variety of lenses, and

using a number of techniques that are effective at building clarity and sug-

gesting solutions. We use the words “lenses” and “techniques” to highlight

the fact that UX architecture, like software development, is not a stepwise

process. The organization of this chapter shouldn’t be interpreted as an

ordered list of steps as in an instruction manual where, if followed precisely,

success is guaranteed. It is an overview of techniques and methods of view-

ing the problem (lenses) that are used by UX professionals to deepen their

understanding of the problem and begin to propose aspects of the solution.

Contextual Scenarios

Contextual scenarios describe the product’s requirements from the user’s

perspective through narrative descriptions of the tasks users will undertake

to achieve their goals when using the product. They are a sort of storytelling

technique that’s meant to give a clearer picture of how the product will need to

behave and what tasks it will need to support, without enumerating them down

210 
  Chapter 7: Initial Product Architecture

Wow! eBook dot Com

<!-- PDF_PAGE: 229 -->

# PDF p. 229

to the tiniest detail. Much as user personas provide a framework for making

decisions through inference and empathy, contextual scenarios tell a story in

broad strokes, leaving the details to be filled in through inference in the minds

of the project team. UX professionals write them by intersecting business goals

with user stories, user goals, and other information discovered in user research.

This is a contextual scenario pulled from our work with Herff Jones to pro-

duce an online yearbook editing tool:

Tina is assembling the homecoming page of the yearbook. She logs in 
to the site and sees the pages she is assigned to. This makes it easier 
for her to navigate directly to the homecoming page. It’s mostly blank, 
but the template her class worked on together over the summer has 
already been applied, so all she needs to do is pick out some photos and 
arrange them on the page in a fun and creative way. Tina opens the 
photo browsing panel and sees lots of photos the photographers have 
taken. She filters the images by “homecoming” and sees about 30 photos 
that have been tagged that way. Tina clicks on a thumbnail to zoom in 
to see the image more clearly and pages through the collection of full-
size photos. This is Tina’s favorite part of working on the yearbook. She 
selects an image and the photo browsing panel goes away. The image 
she selected is now on her layout and she resizes and crops it carefully.

To illustrate why contextual scenarios are a strong means of describing require-

ments, let’s look at just one sentence from this example: “She filters the images

by ‘homecoming’ and sees about 30 photos that have been tagged that way.” This

sentence alone implies the need for many features and capabilities, including:

•	
Photos are digital assets in the system.

•	
Some mechanism for importing digital photos into the system must exist.

•	
Photos can be tagged with properties that describe their subject.

•	
Some mechanism for tagging photos must exist.

•	
There must be some facility for browsing photos.

•	
The photo browsing facility must support filtering of photos based on tags.

Notice that the first four implied requirements fall outside the view of

the user’s activities described in the contextual scenario. The photos have

been imported and tagged before Tina’s activities begin. This demonstrates

the power and effect of designing products around the user’s perspective;

attending to the user’s needs implies requirements and functionality that the

user might never be aware of or personally encounter.

Contextual Scenarios 
  211

<!-- PDF_PAGE: 230 -->

# PDF p. 230

The practice of describing tasks using contextual scenarios that imply but

don’t specify details is in keeping with the discipline of restraint and the

acknowledgment of the weakness of written requirements. UX architects

allow decisions about the specifics of the solution to be made during devel-

opment (when the problem and possible solutions are better understood) by

leaving it to the project team to read between the lines from contextual sce-

narios. By leaving out specifics, it becomes possible to create a form of writ-

ten requirements that are comprehensive in their breadth and are entirely

reliable because they describe only what’s known at only the level of detail

that’s available.

Contextual scenarios are an effective means of elaborating on the framework

requirements because they have the trademark characteristics of framework

materials:

•	
Fixed, reliable, and certain about what’s known

•	
Flexible, inclusive, or permissive about what isn’t known

End result of the “homecoming” scenario

212 
  Chapter 7: Initial Product Architecture

<!-- PDF_VISUAL: p0230-01 -->

Herff Jones eDesign interface used as the endpoint of the homecoming scenario. Document objects appear in outlined boxes on a central page layout with selection handles; tools sit at left, an editing ribbon beneath, a Templates image gallery to the right, and a Preview panel floats in front of the canvas.

[Original crop no Drive](https://drive.google.com/file/d/1VxmZohHGFTxNsCFNt9PSn3Q1IuuTVurH/view?usp=drivesdk) `Imagens/effective-ui/p0230-01.png`

<!-- PDF_PAGE: 231 -->

# PDF p. 231

The sample scenario requires, for example, that a mechanism for filtering photos based on tags exists. But the scenario doesn't attempt to specify exactly how filtering will be accomplished, the nature of and constraints on tags, what other activities might also be available through the same photo browsing screen, and so on. The specifics are left to be decided when things are better understood and when specific solutions are more apparent.

Contextual scenarios can be created in storyboard form in addition to textual form. Storyboards are useful in creating an even more emotionally appealing and implication-rich view into the user's life and needs. They also help keep the project team focused on the wider context and environment in which the user is using the product.

## Mapping High-Level Workflows

A workflow is a sequence of steps the user will undertake to perform a task or accomplish a goal. Workflows can be high-level (pertaining to major sections or functions of the application) or low-level (pertaining to a specific, narrow task). For example, the high-level workflow for sending an email is something like this:

- Enter recipients in the 'To,' 'Cc,' and/or 'Bcc' fields
- Enter a message subject in the 'Subject' field
- Compose a message in the message body editor
- Optionally, choose which email account to send the message from
- Click 'Send'

Note that each step in this workflow is presented and organized in a single application screen (the message composition window).

The Herff Jones example implies a number of different interconnected workflows. Let's focus on just one part of it:

Tina opens the photo browsing panel and sees lots of photos the photographers have taken. She filters the images by 'homecoming' and sees about 30 photos that have been tagged that way. Tina clicks on a thumbnail to zoom in to see the image more clearly and pages through the collection of full-size photos…. She selects an image and the photo browsing panel goes away.

<!-- PDF_PAGE: 232 -->

# PDF p. 232

At a high level, this describes the workflow for placing a picture into a year-

book layout. In the email workflow example, all of the workflow steps are

presented in a single application screen. In this contextual scenario, how-

ever, the need for multiple application screens is implied:

•	
A photo browsing “panel” comprising (at least):

—
—
A photo thumbnail viewer

—
—
A text-input filtering mechanism

—
—
The ability to select a photo to view it full-size

•	
A full-size photo view comprising (at least):

—
—
A single photo viewer

—
—
A means of paging through full-size photos

—
—
A means of selecting the image in view for placement in the layout

So, the high-level workflow implied in the contextual scenario itself implies

that certain application screens exist. Because the existence of application

screens is implied in a workflow, it’s premature and unnecessary to try to

figure out the organization of application screens at this stage. So, the job of

mapping high-level workflows involves identifying those workflows, figuring

out what steps they comprise, and determining an order or organization of

the steps that’s the easiest and most efficient for the users. Most high-level

workflows comprise a number of low-level workflows, too. But unless a low-

level workflow is very complicated, innovative, or represents an unusually

high degree of uncertainty, initial product architecture is typically only con-

cerned with high-level workflows.

The Herff Jones example shows how contextual scenarios can be very use-

ful. They describe what features need to be available to the user, they imply

sequences of tasks users will go through to accomplish goals, and they tell

stories that suggest how the functionality of the application needs to be

grouped and presented. The story of how a user uses the application should

clearly suggest the pathways she’ll take through it.

214 
  Chapter 7: Initial Product Architecture

<!-- PDF_PAGE: 233 -->

# PDF p. 233

It’s useful to document the high-level workflows of the application early so

the project team can understand how the application’s functionality should

be logically organized from the user’s perspective. The goal here is to map

the workflow from the user’s cognitive perspective rather than from a

systems design perspective. The UX architects also shouldn’t start making

guesses about what application screens need to exist or start detailing low-

level workflows; this should be done later during development.

The following figure is an example of a high-level workflow that shows a

single point of entry and several possible outcomes. The primary path is

highlighted.

Sketching Low-Fi Visual Representations of 
Requirements

A full understanding of how functionality might be exposed to the user can be

elusive until you start to visualize it. Although the bulk of the work of building

detailed wireframes and mockups of application screens shouldn’t occur

until development begins, early sketches on a whiteboard or low-fidelity

“paper prototypes” can be useful as a technique for deepening the understand-

ing of the problem.

Sketching Low-Fi Visual Representations of Requirements 
  215

<!-- PDF_VISUAL: p0233-01 -->

A high-level user workflow starts at one entry circle, traverses two initial screens, then branches into paths labeled 1, 2 and 3. Yellow arrows emphasize the principal branch through path 1 and a sequence of later screens to a mail outcome. Gray alternatives include routes to other mail icons and a telephone, and a curved return loop at path 2.

[Original crop no Drive](https://drive.google.com/file/d/1v-jtr-7UZ4bWLuccjR3jMTS5LBslKSZn/view?usp=drivesdk) `Imagens/effective-ui/p0233-01.png`

<!-- PDF_PAGE: 234 -->

# PDF p. 234

Sketches can be-and often are-simply pen and ink drawings on the back of napkins and on scrap paper. The goal of the sketches isn't to produce detailed requirements or firmly suggest how screens should be organized and composed, so they needn't be detailed, polished, or even accurate. Again, these sketches are simply a technique that can be used to explore and build a better understanding of the requirements.

This picture shows some of the early thinking done for asset management in the Herff Jones eDesign application. There are rough interface elements shown in different arrangements and control clusters shown in different positions on the 'screens.'

## Examining Key Features and Interactions

Though the initial UX architecture stops short of examining and specifying low-level details of the solution, there might be some details that call for early exploration. You might be planning a feature that has never been done before, presents a significant challenge, or that introduces a radically new approach to its workflow or interaction design. You might also be contending with stakeholders who are skeptical or having difficulty picturing how key components of the product will work. Anything that's new, innovative, or challenging is bound to come with more than its fair share of unknowns and risks, and these should be examined during the initial product architecture stage.

The success and viability of the product often depends on finding a good solution to these key problems. You'll want to proceed into development with the confidence that they can be solved within the constraints of the project. To reduce the degree of risk and uncertainty surrounding these problems, UX architects can do a much deeper exploration of the problems and their potential solutions than would ordinarily occur this early in the project. These explorations can take the form of some basic wireframing to illustrate interactions on paper, but might be as complex as a building a working prototype of the feature. Success in an exploration might be in proving the technical feasibility of something, in receiving stakeholder approval and support, or in receiving positive feedback on the feature from sample users. The more risk there is in a given detail, or the more dependent its success is on user acceptance, the more important it is to create a higher-fidelity prototype.

<!-- PDF_PAGE: 235 -->

# PDF p. 235

Setting a Style Vision

The visual design of a product’s UI can have different tones, moods, and

stylistic genres depending on the product’s audience and the purpose. Some

software—educational applications for children, for example—are resplen-

dent with candy-colored interface elements, use happy or goofy text styles,

and emphasize fun, simplicity, and accessibility. Products made for profes-

sional stock traders tend to have very subdued tones and a relatively austere

aesthetic, focusing on effective delivery of information without distractions

from the interface design itself.

This doesn’t mean that UI design is important for the children’s application

but unimportant for the stock trader’s application. UI design considerations

are critical to the experience of using the application, no matter what the

intended experience might be. Many people believe that in enterprise or

heavily data-focused applications, the UI design needs to “get out of the way”

and isn’t an important concern. But even in cases that demand an extremely

austere UI design approach, the design still significantly affects the subtleties

Lo-fi sketches on a whiteboard

Setting a Style Vision 
  217

<!-- PDF_VISUAL: p0235-01 -->

Whiteboard lo-fi page and two-page-spread sketches show draft side toolbars and object placements. Readable labels include Asset Manager, Upload + metadata and Page Edit. Rough arrows connect alternate page or manager layouts.

[Original crop no Drive](https://drive.google.com/file/d/1be0uszel_0_ZF0nKp7KCLiRelk54zoso/view?usp=drivesdk) `Imagens/effective-ui/p0235-01.png`

<!-- PDF_PAGE: 236 -->

# PDF p. 236

that create the experience of using the application. Stock traders don’t need

an application that will entertain them, delight their budding senses, and

seize their fickle attention like children do. But they do need to feel that the

application is high quality, professional, reliable, and sophisticated. So, one

of the goals in initial UX architecture is to set out a mood and style vision for

the product that sets the right genre and purpose associations for users.

Like art and fashion, software UI design has distinct genres as well as design

trends that change over time. Modern UI design trends are recognizable

even to people who aren’t actively paying attention. The Web 2.0 trend has

been accompanied by its own relatively distinct genre of web design. As long

as Web 2.0 is seen as cutting edge, design styles from the Web 2.0 genre will

be associated with modern, sophisticated software. We’re frequently asked

to design interfaces that are “clean” or “airy” or “crisp,” using “friendly” UI

elements and iconography. Clients requesting this are typically expressing

the desire that their application UI look modern and sophisticated, because

at some conscious or subconscious level they’ve noted that those character-

istics are present in many of the cool new things. The product UI design is

also a means of expressing the brand goals of the product or of the company

generally.

It isn’t important during UX architecture to lock down the precise color pal-

ette, iconography, or other specific elements of the UI design for the product.

But it is useful to begin with a general sense of the mood, genre, and experi-

ence that the UI design will ultimately need to convey. The attributes of the

experience or of the brand that you’re trying to create are difficult to express

in words. In setting the style vision for the product during UX architecture,

vague understandings and expressions of visual ideas can be made concrete.

That will give clear direction going forward and ensure stakeholders are

all imagining and expecting the same things. This initial style vision will be

the framework within which future visual design work is done. It also helps

members of the project team visualize what the product will eventually look

like so they have an easier time imagining their contributions in context of

the whole product.

218 
  Chapter 7: Initial Product Architecture

<!-- PDF_PAGE: 237 -->

# PDF p. 237

To begin developing a style vision, UX architects often ask stakeholders to make lists of other products, websites, print advertising, and brand design that stakeholders feel are representative of their style goals for the product. There's rarely an existing product that exactly represents the stakeholders' goals for their own products, but with enough examples, UX architects can get a clear sense of them. UX architects and UI designers are deeply immersed in the genres and design trends of software UI design, so they can readily support stakeholders through this process. They can help stakeholders clearly express subjective concepts, provide illustrative examples of ideas, and work to corral opinions to an outcome that their professional experience suggests is correct.

Based on the suggestions from stakeholders, and using some of their own materials, UX architects and UI designers document a vision of the design goals for the product using what are called mood boards. Mood boards are essentially collages of images, colors, and designs pulled from various sources that, in aggregate, give a clear suggestion of the product's design mood, genre, and approximate color palette.

Mood boards can also be a useful tool in getting some early user feedback on the design direction. On the Herff Jones eDesign project, we had internally arrived at a visual direction for the product that was consistent with other professional design applications. The interface was intentionally dark to boost contrast with the lighter content that users would be developing. But we began to worry that this approach might be off-putting to the primary users of this app-teenage girls. We were both right and wrong. The users we tested the visual concepts with appreciated the contrast but needed some deeply saturated colors interjected to maintain their interest. A new set of mood boards that balanced high contrast with very saturated colors in the controls seemed to resonate well right away when we tested it with users.

<!-- PDF_PAGE: 238 -->

# PDF p. 238

220 
  Chapter 7: Initial Product Architecture

<!-- PDF_VISUAL: p0238-01 -->

First style exploration emphasizes black surfaces, burgundy or bright pink edges, red silhouettes, pale embossed stock and typography. Several different textures and examples are placed side by side.

[Original crop no Drive](https://drive.google.com/file/d/191m7huFTcE974Y5rrIvz7SaLHcBTcvIj/view?usp=drivesdk) `Imagens/effective-ui/p0238-01.png`

<!-- PDF_VISUAL: p0238-02 -->

Second style exploration has a vivid red Lorem Ipsum banner above a grid combining lime, yellow, black and red. Examples in the grid include a geometric yellow disk, an illustrated eye, a black skull silhouette and the words Jack and Jill.

[Original crop no Drive](https://drive.google.com/file/d/1DlEn2jlcBLLZqlfi4DnsYaNTb7ortvRd/view?usp=drivesdk) `Imagens/effective-ui/p0238-02.png`

<!-- PDF_VISUAL: p0238-03 -->

Third style exploration uses a quieter palette of slate blue, gray, black and pale blue. Wide blocks and small dot markers divide the composition; photo and sketch tiles sit along the bottom.

[Original crop no Drive](https://drive.google.com/file/d/1f_OGqB2mS51W7jYjEA-VWJUoK9ZSxWfE/view?usp=drivesdk) `Imagens/effective-ui/p0238-03.png`

<!-- PDF_PAGE: 239 -->

# PDF p. 239

Developing Nomenclature

The decision of what to call certain objects and features within an applica-

tion, or how to label its buttons and data, can be surprisingly difficult. Users

look to the names and labels of elements of the product for cues in under-

standing how to operate the product and what results to expect from the

actions they take. For example, we recently did usability testing on a product

where the word “Loupe” appeared next to a magnifying glass icon in an inter-

face that we designed. The target user set didn’t know what a loupe was, so

they avoided or overlooked the magnifying glass, even when asked how they

would zoom in on images. As soon as we removed the word, users found and

used the zoom feature without hesitation.

Nomenclature is also important to the project team as they build the prod-

uct so there’s no confusion about what they are discussing and how aspects

of the product are meant to work and be perceived. Simple words such as

“select,” for example, might have specific and important meanings in the

context of your product. In an image editing tool, “select” means to grab a

section of pixels in an image using a lasso, marquee, or magic wand tools; it

doesn’t mean to “choose” an option. Significant areas and high-level work-

flows in the application will need agreed-upon names so, for example, when

someone talks about “asset management,” everyone will know what he’s

talking about. One way to settle nomenclature questions is to use analytics

tools such as Google Keywords to see the words that people use when search-

ing for products like yours. Another way to learn what nomenclature to use

is by paying very careful attention to how users talk about the product dur-

ing user interviews. Often, the way that a business refers to features and

products will be very different than how their customers think about them.

You should start a centralized glossary of product-related terms during ini-

tial architecture and maintain it through the full course of the project. This

will simplify collaboration by project team members and stakeholders and

will also help the people doing QA and user documentation at the end of the

project. You can maintain the glossary in whatever way is most convenient

for you and your team. We’ve used Microsoft Excel and Word documents,

project wikis, and other online collaboration tools to manage this.

Opposite page: Example moodboards

Developing Nomenclature 
  221

<!-- PDF_PAGE: 240 -->

# PDF p. 240

Technical Architecture

Though the bulk of the software engineering work will be done during the

development stage, key aspects of the technical architecture need to be iden-

tified and locked down early. The issues addressed in technical architecture

are foundational decisions that are generally irreversible, or they are explo-

rations of anticipated stress points and dependencies to ensure that major

foreseeable issues have been identified and mitigated.

The traditional approach to building a complex product is usually to begin

with extensive technical architecture aimed at building out the “back-end”

infrastructure to near completion before seriously considering how a user

will interact with the product. In these cases, the interests of technical

expediency usually take precedence over user needs because the engineer-

ing decisions and progress are all made before the UI and UX get serious

consideration. The “right” decision in engineering is the one that delivers

the quickest progress, not necessarily the one that enables the best UX.

When the team finally gets around to building the UI, its design is primarily

directed and constrained by what the existing technical infrastructure made

possible, rather than what was in the best interests of the users.

For a UX-focused product, the user’s needs and the requirement for good UX

must guide all decision making that happens in technical architecture. While

technical architecture still aims to discover the straightest, easiest, least risky

path for the software engineers, it does so without compromising the user

needs or potential UX quality for the sake of engineering expediency. This

orientation toward user needs has both subtle and profound implications in

technical architecture.

As with UX architecture, the considerations and decisions of technical archi-

tecture should be handled by specialized professionals. Many of the big

decisions will be obvious to an experienced professional, and deep profes-

sional experience is essential to charting the most perilous challenges and

dependencies. This part of the chapter presents an overview of some of the

considerations addressed in technical architecture, but we will assume you

have the support of a professional technical architect.

While technical architec-

ture still aims to discover

the straightest, easiest,

least risky path for the

software engineers, it

does so without compro-

mising the user needs or

potential UX quality for

the sake of engineering

expediency.

222 
  Chapter 7: Initial Product Architecture

<!-- PDF_PAGE: 241 -->

# PDF p. 241

Getting a Lay of the Land

One of the first tasks in technical architecture is to look around the organi-

zation and discover what already exists that might serve as a resource or

shortcut in building the new product. If your company is building a new ver-

sion of a product with the goal of improving its UX, much of the work build-

ing the “guts” of the application for previous versions can, in large part, be

used for the new version. Even if certain materials and code aren’t directly

usable in the new project, they can nevertheless be instructive. They can

give indications of how specific key problems can be solved, what risks and

challenges prior efforts encountered, and how to locate resources to answer

key questions.

Getting a sense of the political landscape affecting the product’s technical

constraints is also important. The IT staff that maintains the existing systems

and acts as the gatekeeper to some of the resources that the engineering

team will require might feel threatened by your project. New projects often

signal changes in their priorities and budgets, or they might even threaten

their job security. Getting an early sense of where political issues might jeop-

ardize successful execution of the product will help you get an early start

on securing political footholds and heading off some of the resistance. In

addition, in cases where a product is deeply entwined with a key business

process, you should identify early on the ways in which the new version will

affect or force change in business processes. This will let you get a head start

on managing the politics and practical effects of the change. Your organiza-

tion’s ability to shift its process to conform to the new demands will be a sig-

nificant component of the risk associated with the project.

Making Platform and Framework Choices

The terms “platform” and “framework” are often used inconsistently and

interchangeably. We consider platforms to be the foundational basis for a

product, including the language used to code it. Frameworks are collections

of libraries, components, and other resources built on top of a given plat-

form to simplify the development of applications on that platform. For exam-

ple, Java Foundation Classes (JFC) is a framework built on the Java platform,

and Adobe Flex is a framework built on the Adobe Flash Platform. Each is

intended to make development of application UIs easier.

Making Platform and Framework Choices 
  223

<!-- PDF_PAGE: 242 -->

# PDF p. 242

The platform and framework choice affects the entire project because it deter-

mines who will develop the application and how they’ll go about it. It also deter-

mines what resources and utilities are available to the team and what constraints

they’ll operate under. Ideally, you’ll be able to select the platform that best suits

the needs of your product, but often the choice has already been made for you

by other factors. If you have access only to an internal development team, then

whatever platform that team is adept in will probably be your only choice. If

you’re building a new version that’s an integral extension of a previous version,

you’ll probably be compelled to use the same platform as the original.

It might be possible to segregate the development efforts, to allow one aspect of

the product to be developed using one platform and another aspect to be built

using a different platform. In cases where the technical guts of the product have

been developed for a previous version and the new version aims to upgrade

the product’s UX, it’s frequently easiest to build the new UI on a platform more

conducive to good UI and UX design. You’ll just need to work in the original plat-

form to develop the API from the existing backend for the new UI layer.

In principle and whenever possible, your desire to build a superior UX

should guide the platform and framework decision. The development plat-

forms and frameworks that represent the shortest engineering path to a

feature-complete solution often don’t lend themselves to high-quality UX. Sun

Microsystems’ Java platform is very mature, has a tremendous number of

available frameworks and libraries to suit any possible goal, and has one of

the largest communities of professional development talent. However, until

Sun’s recent release of the nascent JavaFX platform, it was extremely difficult

to create good UX using Java. On the other hand, technologies such as Adobe’s

Flash Platform and Flex framework, as well as Microsoft’s Silverlight, aren’t

good for developing the backend workings of the product but are vastly bet-

ter at building superior frontend UX.

Understanding Data Requirements

Generally speaking, software has three primary data considerations:

•	
How application data will be stored in and retrieved from databases

•	
How asset data (images, documents, files, and so on) will be stored and retrieved

•	
How data will be trafficked between the places it’s stored and the places it’s

needed or created

224 
  Chapter 7: Initial Product Architecture

<!-- PDF_PAGE: 243 -->

# PDF p. 243

It’s frequently the case that the databases will already exist—customer data-

bases, sources of financial market information, merchandise sales data, and

so on. In these cases, the main challenge is figuring out how the product will

access those databases and what the product will require that can’t be han-

dled using existing databases. Applications that deal with significant volumes

of asset data (Flickr, for example, handles millions of images for its users) must

have a plan for how those files will be stored and retrieved, as well as how the

storage requirements will scale as the volume of asset data increases.

When dealing with external databases and repositories of asset data, the

server managing that data usually isn’t in the same room as the computer run-

ning the software that needs that data. In rich Internet applications, for exam-

ple, the computer running the software (the “client”) is in the user’s home or

office, but the data is in a server farm somewhere in another state, country, or

continent. Also, large enterprise applications usually rest on third-party CRM

systems spread across multiple locations, all working off of the same data.

Technical architects need to develop a plan for how this data will get to and

from the client software securely and reliably and, if large volumes of data are

involved, how the bandwidth demands and costs will be managed.

Mapping Interactions with Other Systems

Software products often rely on external systems to handle certain functions,

provide access to certain types of data, and shortcut certain challenges. The

software that airline passenger service agents use, for example, relies on a tre-

mendous number of external resources. Each resource is a wholly separate

system of software, data, and hardware operating in other (“remote”) loca-

tions and based on different platforms. Each of the following functions avail-

able to a passenger agent is managed by a separate system:

•	
Searching available future flights and routes

•	
Booking reservations

•	
Managing frequent flyer information

•	
Creating tickets for reservations

•	
Managing check-in operations

•	
Creating baggage tags

•	
Managing preflight boarding and gate operations

•	
Checking flight statuses

•	
Handling lost baggage claims

Mapping Interactions with Other Systems 
  225

<!-- PDF_PAGE: 244 -->

# PDF p. 244

If airline passenger service agents had to connect to and be familiar with all

these systems individually, their jobs would be extremely difficult. Instead,

access to all of these capabilities that exist on different remote systems has

been brought together in the passenger service agent’s client application.

Developers of the client application need to be able to connect to and rely on

these external systems without having to understand how they work or hav-

ing to worry about whether they might be malfunctioning. This is a reflec-

tion of the concept of abstraction that’s at the core of how object-oriented

programming works. The use of external resources is meant to save the

project time by letting the current development effort focus only on new

and improved developments without having to reinvent any wheels. But this

benefit is realized only if the external systems are easy to interact with and

are entirely reliable in performing their designated roles.

One of the most critical parts of technical architecture, then, is investigating

the available external resources in an effort to understand their capabilities

and to assess their completeness and reliability. Following that investigation,

technical architects map precisely how the client application will interact

with the external resources in something called an application program-

mer interface (API). APIs allow the developers of the client application to

interact with the external resources without knowing how those resources

work. They also make it possible to make changes and improvements to the

external resources independently without disrupting how they interact with

the client applications. To put it simply, APIs define what requests the client

application will make, exactly how it will make them, and exactly how the

responses will be provided by the external resources. This makes it so the

only thing the developers of the client application need to be concerned with

in interacting with the external resources is making their requests conform

to the API and preparing for responses in the form defined in the API.

Although connecting to external resources presents some of the greatest

opportunities for cost savings, it can also represent the greatest risk to the

success of the project. It makes it so the project’s success is dependent not

only on the project’s own development effort, but also on the reliability of

the external system and its fidelity to the API. Problems with external sys-

tems can cause huge losses of time in software engineering. The problems

226 
  Chapter 7: Initial Product Architecture

<!-- PDF_PAGE: 245 -->

# PDF p. 245

often aren’t immediately apparent and engineers are forced to spend their

valuable time searching for the source of unexpected behaviors, only to dis-

cover they’re originating from an external system and not from their own

code.

Ideally, by the time your project begins, all of the external resource devel-

opment has long been finished and all APIs have been thoroughly tested

so they’re reliable and trustworthy. External resources are, however, fre-

quently under development at the same time as the client application.

Sometimes the resources are new, and sometimes old ones need additional

special development of an API to expose some capabilities that previously

weren’t available. In these cases, engineers on the client application project

can find themselves contending with unexpected changes to the API or inter-

acting with APIs that represent functionality that hasn’t been finished or

thoroughly tested. This always causes slowdowns in the project.

Even if the engineers are prepared for the possibility that the external

resource might not behave as expected, they’re still forced to spend time

developing coping measures that help them test their code in the absence

of a reliable external resource. And as the external resource development

nears completion and client application engineers begin connecting to it,

the bugs in the external resource become bugs in the client application.

Additionally, engineers on the external resource project might, unbeknownst

to the client application engineers, make well-intentioned changes that sud-

denly cause a cascade of failures in systems that were working just hours

prior.

External resources are very important to keeping the project focused and

efficient but can also be the source of nightmarish problems, so technical

architects pay special attention to these dependencies in planning the project

and assessing risk. Risk arises from unknowns and uncertainty, and external

resources represent their own set of unknowns and uncertainty. Issues in

the external resources can be especially pernicious because the client appli-

cation’s project team has less visibility into and control over the external

systems. Technical architects aim to reduce these risks by working to under-

stand to what degree the external resources can be trusted and by working

out thorough, thoughtful APIs that help narrow the field of risk.

Mapping Interactions with Other Systems 
  227

<!-- PDF_PAGE: 246 -->

# PDF p. 246

Finding Shortcuts Through Third-Party and  
Open Source Components

As they assess the project’s requirements, technical architects will identify

features, required components, and other elements of the product that present

a particularly high degree of risk or difficulty. Wherever possible, it’s prefer-

able to employ an existing solution to these elements rather than develop

them from scratch. This not only saves engineering time, but greatly reduces

the risk contained in the unknowns of developing that element from scratch.

It’s also helpful to use existing solutions for elements of the application that

are disproportionately difficult to build in relation to their significance in the

broader product; this helps the team focus on the important problems.

A good example of this type of element, which occurs in many products, is

a “WYSIWYG” (what you see is what you get) HTML editor. These allow the

user to create and edit HTML documents complete with tables, pictures,

links, and other rich elements by manipulating the document visually rather

than by editing its code. This capability is tremendously complicated to

develop, but it’s frequently a necessity in products that need to allow users

to manipulate rich text, create emails, or build simple web pages visually.

Fortunately, a number of developers and companies have built highly con-

figurable standalone components to solve this problem so that developers

can just plug it into their applications without developing it themselves.

For all of the peculiar diversity of software, there are nevertheless a great

number of features and capabilities, such as WYSIWYG editors, that are com-

monly required. With a little research, technical architects can often identify

prebuilt components from third parties that can allow them to bypass the

effort and risk associated with developing the component’s capability from

scratch. These components might be available through a paid license (the

price is almost always worth it) or might be offered under an open source

licensing agreement that allows them to be used for free, with certain caveats.

Third-party components can save a great deal of time, but they can also pres-

ent risks and downsides that can negate their benefits:

•	
As with external resources, plugging third-party components into your product

makes your product partially dependent on the quality of those components.

228 
  Chapter 7: Initial Product Architecture

<!-- PDF_PAGE: 247 -->

# PDF p. 247

- They can be difficult to customize to fit seamlessly into your application, whether functionally or visually. Prebuilt components provide some mechanisms for customization, but they might not integrate fully with your product. Constraints inherent to the component might limit your ability to make it support good usability or UX. Or it might not integrate seamlessly, both visually and in its approach to interaction design.
- A component's breadth and complexity can cause it to be ungainly and inefficient. Many components are made to be applicable and useful to a broad range of implementations. This can mean the component includes a lot of stuff that you don't need in your product, and that imposes performance burdens. Also, components that try to solve a broad range of problems tend to achieve that breadth of applicability at the cost of the quality of their specific details.
- The licensing scheme for the product might be intolerable for your purposes. There are certain open source licensing schemes that permit free use of the code but in return require that any modifications you make to it be made publicly available. Some even go so far as to require that products built using them be offered for free and never sold commercially. Open source licensing schemes are very standardized, so it's usually easy to figure out whether a given component bears intolerable requirements. Paid licenses for third-party components should also be inspected thoroughly. They can incorporate bizarre and excessively intrusive provisions that might be incompatible with the intellectual property standards of your company or with future licensees of the product.

## Discovering Business Logic

The term 'business logic' has a very specific meaning in the field of software development. Business logic comprises the algorithms, math, logic, and computations that are specific to a business and necessary to the operation of the product. For example, the business logic for an airline ticketing agent application includes the algorithms used to determine optimal flight routes from one city to another. The business logic for a product for a stock brokerage company might include the financial analysis and proprietary computations used to build the reports and charts available through the product.

Essentially, business logic is any complex math or logic that has already been solved by the business and therefore needn't be solved again by the engineering team. The engineers will be required to implement the business logic in code, but simply by following a preexisting solution. It's helpful to identify the necessary business logic in advance during technical architecture, as it provides an understanding of what problems the engineers won't need to solve.

<!-- PDF_PAGE: 248 -->

# PDF p. 248

It’s also important to start identifying the business logic early because it

typically isn’t fully documented in a binder labeled “Business Logic” sitting

on a shelf somewhere in the building. Elements of the business logic are

usually scattered about in existing software code, Excel spreadsheets, or in

the minds of subject matter experts. An early effort to bring it all together

ensures the business logic will be available to engineers just as soon as they

need it. It also helps identify where experts might need to do more work to

more fully develop the available business logic for the purposes of the product.

Software Architecture in Big Design  
Up Front (BDUF)

In Big Design Up Front (BDUF) projects, the “big design” is essentially an

extra-extended initial product architecture stage. Ideally, the initial product

architecture stage should be limited to answering the big questions that can-

not be changed later without significant disruption. Initial architecture in

BDUF is taken far beyond that limit. Professional designers work for long

periods of time to provide a highly detailed description of the solution in

the form of wireframes, graphic comps, system design diagrams, and other

mostly visual materials.

This approach has its advantages. Elaborating on requirements in a visual

form gives a much more accurate and comprehensible picture of the prob-

lem and its solution than you get with written requirements alone. Since

professional product designers will be involved, the solutions described are

likely to be more accurate than thick binders of written requirements pre-

pared by stakeholders. And for some projects, a BDUF effort is absolutely nec-

essary to reassure stakeholders about the road ahead or to meet the require-

ments of a rigidly prescribed software services purchasing process. The per-

ceived advantage is that the end result is an impressively detailed collection

of materials that seem to paint a clear and certain picture of the solution.

This approach is vastly more effective than relying on a thousand pages of

written requirements prepared by nonprofessionals. But it suffers from the

same weaknesses as written requirements, as we discussed in Chapter 3. To

recap some of the key issues:

Business logic typically

isn’t fully documented in

a binder labeled “Business

Logic” sitting on a shelf

somewhere in the build-

ing. Elements of the busi-

ness logic are usually

scattered about in exist-

ing software code, Excel

spreadsheets, or in the

minds of subject matter

experts.

230 
  Chapter 7: Initial Product Architecture

<!-- PDF_PAGE: 249 -->

# PDF p. 249

- No matter how deeply you study the problem in the abstract and on paper, you cannot eliminate uncertainty and the unknown. The earlier you are in the project, the less you understand it because a great number of discoveries, revelations, unknowns, risks, and changes have yet to surface. Any design that's done up front is design that's done from a position of relative ignorance.
- The big design effort delays the commencement of the development process and keeps engineers on the bench and out of the process far longer than they should be.
- It tends to exhaust the majority of the UX design time available to the project. This deprives the rest of the development effort of ongoing support from UX professionals to respond to the inevitable adjustments and changes that result from the discovery of risks, unknowns, stakeholder direction, and other unforeseeable eventualities. This places a greater burden on software engineers to absorb the effects of the adjustments and changes. It also forces them to play the ill-fitting role of UX designers.
- It gives stakeholders the false impression that there is great certainty and a minimum of unknowns in the solution. This can cause them to think their participation is no longer needed and that the rest of the project simply entails fulfilling on the requirements described in this stage.
- It seems to specify a clear, locked-down scope, so stakeholders will expect to have certainty in scope, schedule, and cost. Certainty of scope isn't possible this early in the project, so this sets up stakeholders for disappointments and surprises as the inevitable changes occur.

The core of the error of BDUF as it relates to software architecture is that it attempts to use software architecture to build a complete and accurate picture of the solution. But the problem itself still needs deeper exploration, and the project is ready to have only foundational, critical answers provided. Software architecture should provide those critical answers, but the rest of its purpose should be to improve upon the framework requirements. The framework requirements address the problem, not the solution, enabling correct, just-in-time decisions and solutions during the product's development. The exercise of restraint and a humble recognition of the unknown demand that nothing be asserted as solved or certain before it actually is.

<!-- PDF_PAGE: 250 -->

# PDF p. 250

Project Infrastructure Needs

The practice of software development, including everything from UX archi-

tecture and design through to QA and deployment, requires some supporting

technical architecture that might not already be in place in your company.

This infrastructure supports the collaboration that occurs amongst project

team members, protects data against catastrophic loss, protects the code base

from errors, and supports testing of the code throughout the project. Although

most of the collaboration, coding, and asset development won’t happen until

later in the project, you should set up the infrastructure to support it early in

the project, to ensure that a lack of infrastructure doesn’t impede progress.

Code Source Control

No matter how big the project, and no matter how few developers are work-

ing on it, code source control infrastructure is always extremely important.

You might already be familiar with the names of common source control

systems: CVS, Subversion (SVN), Git, Visual SourceSafe, and others. You likely

won’t need to worry about choosing which is best for your project; develop-

ers usually have strong opinions about which is best or at least have more

experience with one or another.

Source control systems perform many critical functions:

•	
Maintaining one centralized code repository for everyone to work from so

everyone is working from the complete and most current version of the code.

•	
Periodically backing up the entire repository.

•	
Keeping copies of every single version of every element of code. This is useful

in cases where a new version of some element causes problems and needs

to be rolled back to the previous version; it also provides a record of what

changes were made by whom and for what reasons.

•	
Preventing engineers from accidentally overwriting one another’s work if

they’re working on the same element at the same time by alerting developers

to conflicting versions and allowing them to be easily merged.

•	
Supports “branching” of the code base in cases where two different versions

that share a common base need to be managed and maintained.

Even on projects with only one engineer, a source control system should be

considered mandatory. Besides preventing catastrophic losses of data, it elimi-

nates the risk that the developer will make some unknown mistake and spend

232 
  Chapter 7: Initial Product Architecture

<!-- PDF_PAGE: 251 -->

# PDF p. 251

substantial time trying to discover and fix it. It also serves as a good historical

reference so the developer doesn’t have to solve the same problems twice.

Graphic Asset Management

Through the course of the project, the UX and UI designers will generate a

tremendous number of graphic assets. Some will be intermediary or explor-

atory materials such as mood boards and wireframes, whereas others will

be files containing graphics intended for use directly in the product. Like

software code, the graphic assets will be the subject of collaboration. It’s

useful to maintain historical versions of all of these files to permit rollbacks

to previous versions, to provide a reference to earlier ideas, and to serve as

redundant backups. But unlike with software code, there aren’t strong solu-

tions for managing graphic assets in a controlled repository.

Nevertheless, it’s important to do some planning and put the necessary

infrastructure in place to support collaboration over and protection of

graphic assets. Without a plan and infrastructure, people will usually share

assets through email. Besides putting a strain on email bandwidth and stor-

age, this approach can lead to overlapping, competing, or diverging versions

of the same files. Everyone needs to be working off of one central source

of the most current assets to prevent duplicated work, confusion, and lost

data through accidental overwriting. The assets, along with significant prior

versions of the assets, should be stored in a central location that’s regularly

backed up so the death of a single designer’s laptop or a single server hard

drive can’t set the project back by weeks.

There are some products that help support centralized management of

files like graphic assets. We use Adobe Version Cue because it’s strongly

integrated into the Adobe suite of products that our designers use. As with

code source control systems, your designers will likely have a preference

of what system or method to use. Even without the aid of a product, most

of the needs of graphic asset management can be met by doing some basic

planning. A centralized, backed-up storage area should be set up. A simple

mechanism for designers to consistently “check out” files to work on and to

“check in” new versions of the files should be agreed upon. And a consistent

file-naming scheme should be established so specific assets can easily be

found and the most current version of each can easily be identified.

Graphic Asset Management 
  233

<!-- PDF_PAGE: 252 -->

# PDF p. 252

## Testing Infrastructure and Environments

Testing software code isn't something that happens all at once at the end of a project during the QA stage. Software engineers constantly test their code piece by piece (this is called unit testing ) to ensure that each piece appears to work properly in isolation. As the code base grows larger and these units of code become more interdependent, it becomes important to test larger sections of the code or even test the entire code base. These tests ensure that recent changes or developments haven't created adverse effects or caused previously working pieces to start behaving abnormally.

Depending on the size of your project, the infrastructure requirements for ongoing testing can be significant. In most large projects, the entire code base is compiled at least once a day and a long series of scripted tests are automatically run against it to check whether the changes made during the day caused any of the automated tests to fail. In more complicated projects, engineers and automated testing systems need to pull together and compile subsets of the code, or a range of configurations of the code, to test larger units and various test cases. This type of testing requires specialized software and development environment configurations. The engineers on the project should have a strong understanding of what they need and how to set it up. It's just up to you to anticipate and respond to their needs.

It is also typically necessary to test the code within hardware and software environments that simulate how the final product will be deployed. If the product has dependencies on external resources, the individual engineers' development machines often won't have direct or realistic access to those resources, so they must test their code within an environment that does. The engineers might also be using computers that aren't similar to the client machines that actual users will have. Engineers' computers are usually much higher performing and configured differently than users' machines. Or engineers might be developing on a Mac when the majority of the user base uses Windows-based computers. In these cases, engineers must have access to machines that have a range of capabilities and configurations that are typical of the users' machines.
