# The Iterative Development Process

<!-- PDF_PAGE: 253 -->

# PDF p. 253

## Chapter 8

## The Iterative Development Process

<!-- PDF_PAGE: 254 -->

# PDF p. 254

Though the iterative development process gets only one chap-

ter in this book, it should represent the majority of your project’s work,

budget, and lifecycle. The business planning, user research, and initial prod-

uct architecture stages give a broad-strokes view of the solution, and the

development stage is where the understanding of the problem and its solu-

tion is deepened, refined, and finally implemented. Entering the development

process, you should have answers to the foundational questions that are the

high-level absolutes for the product, but every other question remains to be

answered. The development stage is the time where the team does the greatest

measure of investigation of the problem and its solution; in other words, most

of the project’s design work occurs during development. The development

stage is also the time when all of the unknowns finally surface, to which you

must quickly and flexibly respond. Through the preceding chapters, we’ve

encouraged you to exercise restraint in the early planning and architecture

of the product. In development, that restraint pays off. Having more room

for all of the design work involved in development makes it easier to deliver

a complete and high-quality product.

236 
  Chapter 8: The Iterative Development Process

<!-- PDF_PAGE: 255 -->

# PDF p. 255

Remember that for UX-focused projects, the meaning of “development” is

more expansive than the ordinary connotation. The development stage

involves much more than just software engineering. It is a collaborative

problem-solving effort that includes (ideally) all perspectives—business,

UX design, UI design, software engineering, and users. Bit by bit, feature by

feature, the problem that was described in the framework requirements

and through initial product architecture is reduced into a working solution.

Each aspect of that solution will be discovered through some combination

of UX design, UI design, and software engineering, all within the governing

constraints set by the business and users.

Remember that software engineering is a design practice just as 
much as UX and UI design are. Design, in the sense that we use it, is 
a creative problem-solving effort. Sometimes the solutions to those 
problems take a visual form: UI designers produce interface comps, 
UX designers produce wireframes and storyboards. Sometimes the 
solutions aren’t visual: UX architects create contextual scenarios and 
software engineers produce code. But in every case the solution is 
arrived at through a thoughtful, creative process of problem solving.

The notion that everyone on the team has a hand in the development process

is one of the key ideas that separates UX-focused projects from traditional

projects (where only software engineers work in development). The respon-

sibility for a good UX outcome falls on all members of the team working in

all professional disciplines, and their responsibility persists through the full

course of the project—including, and especially, through development.

Those who place too much trust in the value of upfront planning usually

think of the development stage as the time when existing designs are imple-

mented (like the construction stage in a bridge-building project). But the

work done in development is a process of tandem design, testing, and imple-

mentation. It’s more a process of creativity and directed experimentation

than it is a construction project. The majority of time is spent on the study-

ing, designing, and testing that lead to the solutions. Those solutions must be

discovered; they are not arrived at immediately or directly.

The Iterative Development Process﻿ 
  237

<!-- PDF_PAGE: 256 -->

# PDF p. 256

Software products are too enormously complex to approach as a single,

monolithic concept and development effort. For progress to be made, the

product must be broken into pieces that are small enough to be understood,

designed, built, and tested. Software engineers do this constantly by parcel-

ing a component’s functionality into approachable, reusable logical pieces

and devising ways of combining those pieces to create the desired compo-

nent. This assembly of smaller pieces into a large whole is one of the things

that seems to suggest that building software is like a construction project.

In Chapter 3, we discussed how in bridge-building projects there’s a perfect

design for the project to keep reorganizing around, even as unexpected

issues come up during the construction project. In software, though, there is

no such perfect design of the final product. That design is being developed in

tandem with the actual building of the product.

This means that, unlike a construction project, it isn’t possible to parcel up

everything in a software project in advance. Without knowing what the solu-

tion to the puzzle looks like, you can’t break it up into small pieces. So then

how can the project team break up the products into approachable, logically

significant pieces? By using an iterative approach to developing the product.

Iterations are essentially short, focused sprints in which a narrow problem

is investigated, and a possible solution is designed and implemented. The

entire development process consists of iterations, starting out with small

ones that address the narrow universe of what’s known, and growing to

much larger ones as the product is understood and implemented more fully.

In this chapter, you’ll learn how an iterative approach to development makes

progress easier and helps avert many of the common causes of failure in

software projects. Remember, though, that there’s no universal, perfect

approach to methodology or process in software. For this reason, we’ve

kept the discussion in this chapter at the level of the principles and benefits

sought after through an iterative approach to development, rather than

attempting to prescribe a one-size-fits-all approach for all projects.

238 
  Chapter 8: The Iterative Development Process

<!-- PDF_PAGE: 257 -->

# PDF p. 257

Regarding “Process”

There’s a risk that all the talk of process and flowchart-like diagrams coming

up in this chapter might make you fret too much about whether you’re prop-

erly adhering to prescribed procedures. Successful approaches to building

software are not about rigid processes, flow charts, or strict methodologies.

No project is alike, and so there’s no single approach that will work for all

possible projects. There are, however, a small number of principles that we’ll

describe in this chapter that serve as veritable beacons by which you can

navigate through the rocky, dark, unexplored sea of your project. By steer-

ing the project as closely as you can toward these principles, even if you’re

not able to fully achieve them, you will make the project less rocky and the

results more successful.

Iterations and Feedback

Much of what goes on during development is akin to the process a scientist

goes through to make a discovery. The scientist develops a hypothesis, and

then undertakes a series of experiments to test and explore it. At the end of

each experiment, the scientist looks at its results, and based on them decides

how to modify the hypothesis or the course of experimentation. This process

involves a lot of trial and error. Each experiment represents a single itera-

tion that helps the scientist incrementally develop a more accurate under-

standing of the truth he’s investigating.

An artist creating a painting follows a similar process. He applies a few lines

or a few strokes of the brush and steps back to look at the result. Responding

to what he sees, he then adds or modifies lines and brush strokes to bring

it closer to the goal and repeats this iteration until the painting is complete.

Neither the scientist nor the artist expects to get the theory, painting, or any

component of either right from the very first attempt. Neither has a perfect

image or design of what the solution to their problem should be. Both are

following processes of planning, experimentation, study, and trial and error

that require many iterations, each representing some degree of failure, to

home in on the right result. Figure 8-1 shows a very simple iterative process.

Iterations and Feedback 
  239

<!-- PDF_PAGE: 258 -->

# PDF p. 258

Figure 8-1. A simple iterative process

This should be a familiar process that is naturally at work in any software

development project. Designers iterate on their own work to produce final

designs, software engineers iterate on components to build robust results,

and stakeholders propose, discuss, analyze, and revise concepts and con-

straints. At this point in the history of software development, it would be

a surprise to discover a team that didn’t use an iterative process, at least

within the confines of each of the professional disciplines.

The crucial step in the scientific process is the moment the scientist takes

to analyze the results of the previous experiment and make thoughtful,

directed adjustments to the hypothesis or next experiment. For the artist,

that crucial step is when he steps back to the canvas to take in what he’s

done and decides what needs to be done next. This element of building feed-

back—of surveying and learning from the current state—into the design pro-

cess is what allows positive progress to be made. Without feedback, the sci-

entist would be lost in an endless series of random, aimless experimentation,

and the painter would toil endlessly on a painting that’s always changing but

never improving. Feedback in iteration is the heart of what makes an itera-

tive process useful; it’s what makes it productive and purposeful. This con-

cept applies just as much in software development as in art or science. The

goal is to make purposeful, intentional steps in an ever-improving direction.

240 
  Chapter 8: The Iterative Development Process

Feedback in iteration is

the heart of what makes

an iterative process useful

or even purposeful.

<!-- PDF_VISUAL: p0258-01 -->

Figure 8-1 simple iterative process. EXPERIMENT AND CREATE TESTS → REVIEW AND ANALYZE. REVIEW AND ANALYZE returns FEEDBACK AND RESULTS to EXPERIMENT AND CREATE TESTS. The forward arrow is PROGRESSIVE ITERATIONS. NO SUBSTANTIAL FLAWS leads to SUCCESSFUL RESULT.

<!-- PDF_PAGE: 259 -->

# PDF p. 259

At the end of each iteration in software development, the project team

should have a better understanding of the overall problem and of the solu-

tion they’re attempting to craft. Each iteration represents an investigation,

the findings of which are analyzed and used to determine the course of the

next iteration. Each iteration exposes unknowns and advances the team’s

understanding of the problem and the solution. More iterations mean more

opportunities for the team members to refine their knowledge. As their

understanding develops and gains accuracy, they become better at designing

solutions and directing the course of development.

Frequent iterations mean that those moments of feedback—of stepping back to

assess what’s been done and determine what needs to happen next—happen

more frequently. And the shorter the iterations are, the less time it takes to

arrive at a point of receiving feedback and making a course adjustment. As

well, shorter iterations mean that less is invested in each round of trial and

error. Frequent, small errors are much easier to learn and progress from

than a few enormous, infrequent ones. The longer an iteration goes without

feedback, the wider and deeper the opportunity for the effort to go signifi-

cantly and irreversibly off-course becomes.

We briefly examined this concept in Chapter 3 in the section entitled

“Efficiency and the unknown.” A waterfall process is weak in its siloed and

limited opportunities for feedback. This tends to mean a lot of work is done

and most of the budget expended before anyone realizes how far off course

they’ve gone. This frequently results in total catastrophe and requires expen-

sive, major course corrections. The cost of this approach is further com-

pounded if the team fails to switch from a waterfall process to something

more iterative after the first delivery, such as an agile process. Though an

iterative project might head off in the same wrong direction as a waterfall

process, the discovery of the error and the resulting course correction occurs

much earlier and benefits from much more valuable feedback. Figure 8-2

demonstrates this clearly.

Iterations and Feedback 
  241

Wow! eBook dot Com

<!-- PDF_PAGE: 260 -->

# PDF p. 260

Figure 8-2. Error and course deviation in waterfall and iterative processes

The frequency and timeliness of feedback is what distinguishes healthy

projects from unhealthy ones. Generally speaking, the more feedback that

is built into a project, the more depth of understanding will go into it and

the more knowledgeable the project team will grow through the course of

the project. It’s also important that the feedback comes from all facets of the

project and from all the professional disciplines involved in building it; more

diverse perspectives provide more comprehensive, robust feedback.

The frequency and timeli-

ness of feedback is what

distinguishes healthy proj-

ects from unhealthy ones.

242 
  Chapter 8: The Iterative Development Process

<!-- PDF_VISUAL: p0260-01 -->

Figure 8-2. Both plots start at PROJECT START and show deviations around a shaded target band. TEAM AGILE METHODOLOGY illustrates 10 closely spaced feedback markers and increasingly small deviations. TEAM WATERFALL METHODOLOGY illustrates three widely spaced feedback markers and larger swings before correction. The diagram does not assign numeric values to the axes.

<!-- PDF_PAGE: 261 -->

# PDF p. 261

And so we’ve introduced the two most important principles behind an itera-

tive approach to development for UX-focused projects:

•	
Improve the efficiency of progress by building in more opportunities for

feedback.

•	
Improve the quality of the feedback by ensuring that it reflects diverse

perspectives.

The means by which you apply these principles depends on the particularities

of your project. But in choosing and then applying an approach to developing

your product, you can judge its likelihood to succeed based on its propensity to

generate more frequent, higher-quality feedback.

The Scope of Iterations

In order to build more frequent feedback into a project, iterations must be

small. As Figure 8-2 showed, the waterfall approach goes through only four

major iterations (each line segment). This means there are only three opportu-

nities for feedback. By contrast, the iterative process goes through about 40–50

smaller iterations (in the simplified diagram, anyway; a real iterative pro-

cess will go through far more than 50 iterations), which means there would

be 39–49 opportunities for feedback. So smaller iterations lead to greater

amounts of feedback, which in turn lead to a smoother ride and better results.

This begs the question of how you decide the scope of an iteration—that is,

how much progress should you expect of an iteration? Iterations need to be

small enough to allow for a high frequency of feedback, but not so small as

to be impracticable. The various submethodologies of Agile methodology

each has its own answer to this, some more complicated than others. For

example, Scrum frames iterations in terms of time, requiring “sprints” of

about two to four weeks. Feedback occurs through a regiment of short daily

meetings, forward-looking and retrospective post-sprint meetings, periodic

planning meetings, and through team structures.

Our inclination is to scope iterations based on functionality rather than

time. An iteration should ideally be concerned with the smallest meaningful

unit of functionality. By “meaningful,” we mean a unit that, though it might

be rather insignificant within the whole scope of the project, is whole unto

itself, meaning that it can stand alone from a UX and software engineer-

ing perspective. To discover these meaningful smallest units, and also to

The Scope of Iterations 
  243

<!-- PDF_PAGE: 262 -->

# PDF p. 262

determine in what order they must be developed, the hierarchy of applica-

tion components must be traced down to its lowest meaningful level.

One way to approach this problem in the beginning is to ask the question,

“What component or feature is the heart or essence of the product?” Think,

for example, of Twitter. What single feature or component truly defines

Twitter? It’s not the capability for users to choose a personal style for their

Twitter pages, nor is it the ability to add metatags to “tweets” (for example,

#iranelection, @someuser). It isn’t even the ability to follow Twitter feeds

of friends. The most basic and core feature of Twitter is the ability to post

140-character messages to a web page. Without this, you don’t have a prod-

uct remotely like Twitter. This capability would therefore be the first focus of

the project. It can be further broken down into two parts: a means for post-

ing new tweets into the Twitter service, and the means for displaying those

tweets on a web page. A system isn’t much good without any data, so you’d

likely start with the posting capability.

This is likely the smallest meaningful unit of functionality within the Twitter

example. This capability requires two components:

•	
A web page with a 140-character text input box and submit button.

•	
The capability of storing the submitted tweet in a database.

But each component cannot stand on its own; each requires the other. A

focus on just the web UI or just the backend mechanisms would make the

focus meaningless from the perspective of either the software engineers or

the UX team, respectively. But taken together, they comprise a function that

can stand on its own and is meaningful to the user, to the UX team, and to

the engineers. That gives stakeholders and users something meaningful to

look at and respond to.

As the project progresses, the focus of subsequent iterations will shift from

the smallest meaningful component to whatever is the next most important,

smallest meaningful increment of progress that can be made. Sometimes this

means that the development of a new component will be undertaken, but

more often this leads to a meaningful refinement of an existing component

or the bringing together of smaller units of functionality to build a larger

aspect of the product.

244 
  Chapter 8: The Iterative Development Process

<!-- PDF_PAGE: 263 -->

# PDF p. 263

## Prioritizing the Subjects of Iterations

At the end of each iteration, you need to take stock of what exists and decide what the subject of the next iteration will be. For a UX-focused product, the decision should be based on the question: what advances the quality of the UX the most? You'll never truly know until the very end of the project how much you'll be able to accomplish and how many capabilities you'll be able to include. This is why it's crucial to prioritize solely according to what will deliver the best improvement to the product's UX. If you've done that, then when you run out of time and money, the product's UX will be as good as it possibly could have been.

The traditional approach to software is to attempt to solve almost all of the backend engineering challenges before beginning to focus on the application UI. With this approach, the software engineers must anticipate the needs of the product's UI and UX and build capabilities to service those needs. But this presumes the UI and UX needs can be anticipated in advance from the requirements, which is never true. This is a repeat of the problematic approach of waterfall and BDUF, with the same problems: much of the time and budget available to the development stage will have been expended before the unknowns related to UX/UI design can be explored. Engineers are left to make decisions without the benefit of feedback from UX/UI design. If backend engineering work gets too far ahead of the UX and UI work, you might run out of time or money without a truly complete product. There might be a depth and thoroughness to the backend, but its capabilities won't be fully carried forward to the UX or UI of the product. This means that the project will have failed to actually deliver on those capabilities, and that the engineering time applied against them will have been wasted.

The UX/UI design and engineering of the product should be moving forward closely in tandem. This ensures that every capability that is engineered is also fully executed, and that everything that is designed is also implemented by engineers. By working in tandem, each team also has the benefit of timely feedback from the other, and can adjust course at the same time in response to risks and unknowns as they're uncovered.

<!-- PDF_PAGE: 264 -->

# PDF p. 264

Finishing Iterations with Something Complete

With each iteration, the result should be something that can stand on its

own. At the end of an iteration, you should have something that every-

one—the software engineers, UX designers, UI designers, stakeholders, and

users—can examine and provide feedback on. This is useful in making sure

everyone on the team has something to contribute to an iteration, leading

to more valuable collaboration and feedback. But it has another, extremely

valuable effect: at the end of each iteration, you have a product.

In the Twitter example, imagine if your project funding had been pulled

after the team had managed to develop only the capability to post 140-char-

acter messages to the Web. This would be a tragedy and loss of the larger

hopes and goals for the product. What wouldn’t be lost, however, is the value

of the work that was done. The capability to post 140-character messages to

the Web would still exist, despite the cancellation of the rest of the project. If

the company decided to resume the project or use that capability elsewhere,

the time spent building it wouldn’t have been wasted.

The value of this increases as the project grows. The longer a project goes on,

the more is on the table, gambled against a good outcome. Every time you

finish an iteration with a functioning product, you essentially take the cash

off the table and bank it in a secure outcome. Whatever might happen next

in the project, the money spent so far has bought something that functions.

And so with each iteration, you’re reducing the degree of financial risk rep-

resented by the project.

Contrast this against the approach often taken to large development efforts.

Rather than put small amounts of money on the table and bank on frequent

payouts, you have to put all of your cash on the table in hopes of one big

payout at the end. Without a focus on producing something complete in

frequent iterations, there’s a risk that everything will be in progress and

nothing will be complete up to the end of the project. When the time or

money runs out, it’s easy to wind up with a product that is 90 percent done

in most respects but not fully complete or releasable. A product that doesn’t

work or stand on its own can’t be released, and is therefore worth nothing.

To make matters worse, you usually don’t realize that you’re going to run out

of time and money without producing anything complete until it’s too late

246 
  Chapter 8: The Iterative Development Process

<!-- PDF_PAGE: 265 -->

# PDF p. 265

to do anything about it. Many projects run like this end up requiring budget

increases, forcing stakeholders to gamble even more money so that all the

money that’s still on the table isn’t wasted.

But if you’ve focused on producing something releasable with each iteration,

you’re in a much less risky position. As the money and time start to run out,

the final scope of the product becomes more apparent. That scope will be

whatever exists after the most recent, complete iteration, plus whatever can

be completed and refined before the timer runs out. Even if that final scope

is somewhat less than some might have hoped it would be, you still have a

finished, working product to show for your efforts. If the project has been

guided by strong framework requirements and a focus on UX, any shortfalls

should be minor in the context of a releasable product that conforms to the

business and user requirements. In this scenario, stakeholders have a choice

of either releasing the product as is or spending more time and money to

add to the scope. This is a much better set of options than the alternative of

choosing between risking more money in hopes of completion or deciding to

lose all of the money invested in the project.

Estimating Iterations

Scoping iterations according to functionality rather than in terms of time

doesn’t mean that time ceases to be an important consideration. As they go

through successive iterations, the team should not only refine their under-

standing of the product’s problems and solutions, they also should become

more practiced at estimating the complexity of what they need to do. The

accuracy with which the team can estimate the complexity and time require-

ment of reaching goals is a key factor in the risk associated with the project;

the greater the accuracy of estimates, the greater the certainty of being able

to meet objectives within the project’s constraints.

And so as the team scopes iterations, they should also be making time esti-

mates for them. They can do this by estimating how long a given iteration

will take, or by estimating how much can be completed within a given fixed

interval (usually four to six weeks). If the team is diligent and trustworthy,

missed estimates should be less of an indication of a failure and more of a

barometer of risk. If things are taking longer than professionals expect them

Estimating Iterations 
  247

<!-- PDF_PAGE: 266 -->

# PDF p. 266

to, that will apply pressure across the whole project timeline. If the team is

part of the way through an iteration but isn’t on track to meet the estimate,

you have an early warning about risk associated with what they’re working

on. This gives you and the team a chance to respond to that risk by mak-

ing adjustments to the scope of the current iteration or of future tasks and

iterations. How often and how significantly estimates are inaccurate are

also indications of how much unexpected friction the team is encountering,

which is in turn an indication of overall risk. If you’re encountering higher

risk, you’ll need to start preparing to reduce the ambitiousness of the project

to stay within schedule and cost constraints while also trying to mitigate the

causes of the friction creating the increased risk.

The routine of making estimates will, over time, help the project team to

be more and more accurate in making those estimates. The more reliable

their estimates become, the more accurately you can estimate what can be

completed within the project’s constraints. Risk in a project is greatest at

the beginning; this is when the team is the least practiced at making esti-

mates, and also when the least is known about the problem and its solution.

As development progresses, risk should be reduced as the team gets better

at estimating, as they come to understand the problem better, and as the

unknowns surface and are dealt with.

And, finally, setting time goals offers the ordinary benefits associated with

goals and deadlines. It helps focus the team, preserves momentum, and pro-

vides you with a mechanism of day-to-day accountability. Scheduled goals

are also a useful constraint to prevent perfectionism from causing problems.

Basic Iterative Process

To see how feedback operates to the benefit of the project, and why giving

more room to the development stage is important, let’s examine in depth

how iteration works. Figure 8-3 illustrates the flow of progress and feedback

in a basic iterative process.

248 
  Chapter 8: The Iterative Development Process

<!-- PDF_PAGE: 267 -->

# PDF p. 267

Figure 8-3. An iterative development stage



This is a 'basic' process because, as we'll discuss later in this chapter, many more degrees and types of feedback can, and should, be added. This shows how the flow of progress and feedback for each iteration works in a development stage where everyone is involved. Rather than having the different disciplines start and finish their work in isolation and iterating only on their own progress and observations, each group has the opportunity to review all progress being made and provide guidance forward through the project. In any given iterative cycle, the progress and feedback activities would go roughly like this:

1. The team decides what the next focus of progress should be.
2. The UX architecture/design team (which is now working inside the development stage instead of before it) learns from guidance from stakeholders and also from feedback and the results produced by the software engineering team. They produce a more refined set of designs for a given aspect of the product. This progress and any related guidance is fed forward to software engineering, and the results, lessons learned, and risks encountered through the work done during the cycle is fed back to stakeholders.
3. The software engineering team receives guidance from stakeholder reviews of results achieved thus far, along with designs and guidance fed forward from the UX architecture/design team. They construct the component or perform the required changes. The results of their work and any lessons learned or risks encountered are fed back to the stakeholders and the UX architecture/ design team.

<!-- PDF_VISUAL: p0267-01 -->

Figure 8-3 DEVELOPMENT STAGE has three roles: STAKEHOLDER GUIDANCE AND REVIEW, UX ARCHITECTURE AND DESIGN, and SOFTWARE ENGINEERING. PROGRESS AND GUIDANCE goes rightward from stakeholder to UX and engineering and from UX to engineering. FEEDBACK AND RESULTS goes leftward from engineering to UX and stakeholders and from UX to stakeholders.

<!-- PDF_PAGE: 268 -->

# PDF p. 268

4.	
The stakeholders review the results of the work being done by the UX

architecture/design team and the software engineering team as well as

information about unknowns and risks encountered. They provide guidance

to the other teams about how to bring the product more closely in line

with goals and how to adjust course in response to eventualities that affect

schedule, cost, or expectations.

In this setting, all the teams are kept up to speed on the current state of the proj-

ect and any new information and unknowns that are discovered. The accuracy

and quality of their work benefits from their access to the fullest and most cur-

rent understanding of the state of the project. They’re also receiving feedback

from people who represent each of the critical perspectives in the project, which

enriches their understanding and improves the quality of their work.

Figure 8-3 was just focused on the development stage, but the development

stage is one part of a larger product development process. Figure 8-4 shows

the development stage in the context of the larger project.

Figure 8-4. The whole project development lifecycle

The equivalent size of all the parts of the lifecycle in this diagram belies an

important requirement of UX-focused projects: that the vast majority of time

and resources should be spent during the development stage. Through the

preceding chapters, we encouraged you to:

•	
Take a realistic view of the value of upfront planning and minimize how

much time is spent on it.

•	
Exercise restraint in business planning, refraining from making guesses

about the solution before development begins.

250 
  Chapter 8: The Iterative Development Process

<!-- PDF_VISUAL: p0268-01 -->

Figure 8-4. FRAMEWORK REQUIREMENTS contains EXPERIENCE PLANNING → USER RESEARCH. Next is INITIAL ARCHITECTURE, then the DEVELOPMENT STAGE with STAKEHOLDER GUIDANCE AND REVIEW, UX ARCHITECTURE AND DESIGN and SOFTWARE ENGINEERING. Within development, PROGRESS AND GUIDANCE moves right along role pairs, including a direct stakeholder-to-engineering edge. FEEDBACK AND RESULTS moves left, including engineering directly back to stakeholders.

<!-- PDF_PAGE: 269 -->

# PDF p. 269

•	
Acknowledge the “initial” quality of the initial product architecture stage and

keep it focused on only the critical questions without delving into detailed

product design.

All this should add up to less time and money spent on the upfront stuff

and much more time and money available for the development stage. This

is especially important when you consider the bulk of UX, UI, and systems

design has been wrested from the upfront stages and placed into the devel-

opment stage. If plotted against time, or against resource allocation, the proj-

ect might look more like what’s shown in Figure 8-5.

Figure 8-5. Project stages against time and resources

The more time and money available to the development stage, the more iter-

ation that can take place—leading to more feedback and therefore greater

quality and smoother progress.

You might have already noted one very unrealistic aspect of the develop-

ment stage as we’ve described it so far: that the stakeholders could partici-

pate so intensively as to be involved in every iteration. This is rarely a pos-

sibility. We’ve included stakeholders in this way so far because it is the truly

ideal way of doing things; having well-informed, highly engaged stakehold-

ers who provide active feedback throughout the project will result in better

outcomes. And you’re unlikely to risk disappointing or blindsiding the stake-

holders, because they’ll have been involved in progress and decision making

all along the way.

But the ordinary impossibility of having stakeholders involved to this degree

is why we put such a strong emphasis on the role of the project leader in

Chapter 4. Even when the stakeholders have little time to be involved, it’s

critical that their point of view and the high-level business goals for the proj-

ect be taken into intensive consideration all throughout the project. This is

where the project leader, acting as a proxy for the business needs and the

Basic Iterative Process 
  251

<!-- PDF_VISUAL: p0269-01 -->

Figure 8-5 maps FRAMEWORK REQUIREMENTS → INITIAL ARCHITECTURE → DEVELOPMENT on an axis labeled TIME SPENT / RESOURCES CONSUMED. DEVELOPMENT is visibly the longest stage, FRAMEWORK REQUIREMENTS a short first stage and INITIAL ARCHITECTURE a shorter second stage. No explicit proportions are printed.

<!-- PDF_PAGE: 270 -->

# PDF p. 270

goals of the stakeholders, can step in to relieve most of the burden from the

stakeholders. So, a more realistic view of an agile development stage might

look something like what’s shown in Figure 8-6.

Figure 8-6. Project leader acts as a proxy for stakeholders in an iterative 
development stage

In this diagram, the dashed lines represent less frequent feedback and guid-

ance. The project leader participates in the project in the stakeholders’ stead,

but this doesn’t mean the stakeholders drop out of the process altogether. They

must vest a high degree of trust in the project leader, but will naturally expect

periodic updates, and the project will strongly benefit from their guidance.

An additional benefit to this approach is it ensures that the stakeholders deal

only with the project leader and aren’t communicating with and receiving

materials from project team members directly. Most stakeholders, especially

those who are very detached from the project or who are unfamiliar with how

software gets made—like laws and sausages—will need to have feedback and

results “packaged” to a certain degree. The project leader will want to retain

a high degree of control over the stakeholders’ perceptions and expectations

and have an opportunity to properly introduce and explain things.

Mapping Progress and Feedback Across  
Multiple Cycles

The diagrams so far have just shown the structure of iterations within the

development stage, but the development stage is comprised of many itera-

tions. These iterations don’t take place one at a time in sequence, with one

252 
  Chapter 8: The Iterative Development Process

<!-- PDF_VISUAL: p0270-01 -->

Figure 8-6. STAKEHOLDERS are outside the DEVELOPMENT STAGE and exchange progress and feedback with PROJECT LEADER. Inside development, PROJECT LEADER, UX ARCHITECTURE AND DESIGN and SOFTWARE ENGINEERING exchange forward PROGRESS AND GUIDANCE and backward FEEDBACK AND RESULTS. The figure depicts the project leader as the route between stakeholders and the development team.

<!-- PDF_PAGE: 271 -->

# PDF p. 271

being fully completed by everyone involved before the next one commences.

Instead, the progress of the project is a series of interlocking iterations.

There’s a natural order to how each of the professional disciplines partici-

pates in the project: the UX/UI design team proposes a particular solution

in visual terms, the engineering team builds that solution, and the project

leader (or stakeholders) offer feedback on it. While the software engineers

are building a given iteration, the UX/UI design team isn’t sitting idle, but

has rather moved on to the next cycle. At the same time, the project leader is

reviewing the results of the previous cycle. Thus a simplified view of every-

one’s activities across multiple iterative cycles looks something like what’s

shown in Figure 8-7.

Figure 8-7. Simplified multicycle map

So, for example, while the UX/UI design team is working on cycle 3, the soft-

ware engineers are implementing the component specified by UX/UI design

in cycle 2, and the project leader is reviewing the implemented results of

cycle 1. Each passes on feedback based on the discoveries and challenges

encountered and the course changes required as the project moves forward.

Figure 8-7 is, however, oversimplified for the sake of visual simplicity. In

this view, the flow of progress and feedback moves very rigidly from UX/UI

design to software engineering to the project leader, and never in the other

direction or in any other order. Additionally, the UX/UI design team alone

leads the entire project and receives all of the feedback. A highly structured

process like this might in fact be necessary to keep people from being over-

loaded with feedback, but the goal of increasing the amount of feedback still

Mapping Progress and Feedback Across Multiple Cycles 
  253

<!-- PDF_VISUAL: p0271-01 -->

Figure 8-7 simplified multicycle map, cycles 1–5. FRAMEWORK REQUIREMENTS AND INITIAL ARCHITECTURE enters UX/UI DESIGN in cycle 1. Design rolls forward into SOFTWARE ENGINEERING in the next cycle. Engineering rolls forward into PROJECT LEADER (STAKEHOLDERS) one cycle later. Dashed upward connectors return same-cycle feedback into UX/UI DESIGN. Apart from the framework input, the first active designs and implementation/review steps are offset rather than all beginning in cycle 1.

<!-- PDF_PAGE: 272 -->

# PDF p. 272

exists. It’s therefore possible to conceive of a project where feedback and

progress is being shared quite vigorously, as shown in Figure 8-8.

Figure 8-8. Complex multicycle map

This complicated diagram is consistent with the previous diagrams in this chapter

that show the structure of iteration. Progress and guidance is fed forward from

everyone to everyone, and feedback and review is open to everyone, no matter

which cycle they’re currently working on. This level of collaboration is likely to

be difficult to achieve in practical reality, but it’s good to acknowledge the ideal.

Following the more simplified flow can be effective, but it means that it can take

the time span of two iterations before any team has the opportunity to give guid-

ance or receive feedback. This means their understanding of the product will

always be slightly behind the understanding that’s potentially available to them.

Increasing the Amount of Feedback

Increasing the amount of feedback that occurs during the project gener-

ally causes it to be more successful. The amount of feedback that occurs in

a development stage is a direct function of the frequency of iterations and

the amount of time allowed for iterations. The number of iterations can be

increased by giving the development stage the most room possible and by tai-

loring iterations to the smallest meaningful unit of progress. The amount of

feedback is also a direct function of the number of perspectives the feedback

is coming from. With that in mind, you can pull some levers to increase the

amount of feedback that occurs through the development stage.

254 
  Chapter 8: The Iterative Development Process

<!-- PDF_VISUAL: p0272-01 -->

Figure 8-8 complex multicycle map has five columns and rows for UX/UI DESIGN, SOFTWARE ENGINEERING and PROJECT LEADER (STAKEHOLDERS). FRAMEWORK REQUIREMENTS AND INITIAL ARCHITECTURE enters design in cycle 1. Red links carry work and inputs forward across cycles and upward in some cycles. Brown dotted links add feedback between roles and across cycle boundaries instead of giving one linear handoff per team.

[Original crop no Drive](https://drive.google.com/file/d/1EmP0bWuP-ThQhguAplJhdIx4q8vpNCxn/view?usp=drivesdk) `Imagens/effective-ui/p0272-figure-8-8.png`

<!-- PDF_PAGE: 273 -->

# PDF p. 273

Increase collaboration efficiency

Sharing results and providing feedback across teams and iterative cycles is a

collaborative process. To the extent that this collaboration can be made more

effective and efficient, the average duration of iterations will decrease, lead-

ing to more feedback; the effectiveness of the feedback in influencing correct

change will also be increased. Effective collaboration also eases the strain

imposed on the project team by lots of incoming feedback, allowing them to

receive more of it from more sources without disrupting their forward prog-

ress. We usually use a product called Trac (http://trac.edgewall.org) to help

facilitate collaboration on a project. Trac ties into the engineers’ code base

and provides centralized issue-tracking, planning, and discussion features.

This provides a nexus of collaboration that helps us avoid the inefficiencies

inherent to decentralized, email-based approaches and gives the project

team access to information and decisions generated by other people.

Bring in more perspectives

So far we’ve discussed agile approaches in which the stakeholders or project

leader, the UX/UI design team, and the software engineers are working in

tandem and providing feedback to each other. These three points of view are

critical and cannot be excluded if the project is to end with a successful UX.

But there are points of view beyond these three that should, whenever pos-

sible, be included in the project’s iterative cycles.

New perspectives might be found in people within your company whose

views are important but might be underrepresented by the stakeholders. For

example, the Herff Jones eDesign application was conceived, in part, to make

it easier for sales representatives to convince schools to switch to Herff Jones

for their yearbook services. The sales representatives also act as account

managers and customer liaisons, so they are directly in touch with the needs

and concerns of the students and schools. Involving representatives of

groups like this in the development process (even if only for the major itera-

tions) can be a tremendous help.

QA is typically treated as a phase done at the end or near the end of the

development stage. But involving continuous, professional QA all through-

out the development process helps lead to more solid results and reduces

the risk of serious issues or unknowns coming up too late in the project. If

they’re involved in the whole of the development process, or at least in the

Increasing the Amount of Feedback 
  255

<!-- PDF_PAGE: 274 -->

# PDF p. 274

key milestones, professional QA teams can not only dramatically reduce risk,

but they also can add a valuable outside perspective of feedback to the pro-

cess. They might notice things that aren’t noticed by the other teams that are

more deeply engaged in the project. They can alert the engineering team to

problematic areas in the product as it progresses and help to quickly correct

faulty development practices.

The most important additional perspective that can be brought in is that

of the user. The business planning and user research stages should have

yielded a strong framework for making good decisions on the users’ behalf,

but that framework and its application will be imperfect. Many traditional

projects tack on a “user acceptance testing” phase at the end of a project

following QA, but if user feedback is held to after the development phase is

concluded, it doesn’t have an opportunity to positively influence the product

much. It’s impractical to involve users in every small unit of iteration, but

getting user feedback as frequently as possible makes a huge difference.

Testing wireframes, prototypes, components, rudimentary versions of fea-

tures, designs, and other major elements of the application with users on

an ongoing basis ensures the direction of progress is firmly aligned with the

user’s needs. Strong user feedback also gives the team tremendous confi-

dence in the correctness of their path and decisions.

Iteration in Sub-Ideal Project 
Approaches

To better understand how abundant, well-rounded feedback leads to easier,

better results, it’s helpful to examine project approaches that interfere with

feedback: waterfall and BDUF. You might also find yourself forced to make

do with a sub-ideal project approach mandated by your company’s policy or

regulatory constraints. Sub-ideal doesn’t mean failure is guaranteed; it just

means that the path to success will be harder to discern and will be more

troubled. In any case, it’s interesting to note the ways in which a sub-ideal

process differs from a more ideal one, because these differences will be focal

points of weakness and risk that will need to be paid attention to, factored

into estimates, and actively mitigated.

256 
  Chapter 8: The Iterative Development Process

<!-- PDF_PAGE: 275 -->

# PDF p. 275

Strict Waterfall Process

As we discussed at length in Chapter 3, the central fallacy of the waterfall

process is its presumption that each stage of progress can be made perfect

before handing off to the next stage. Stakeholders must set out perfect speci-

fications that inform perfect design requirements, which, in turn, are meant

to leave engineers with a perfect blueprint and no unanswered questions.

Inevitability, though, the specifications and design requirements will be

highly inaccurate. This leaves the software engineers to contend with all of

the unknowns on their own without the benefit of stakeholder or UX design

feedback and within a schedule and budget set based on an inaccurate view

of scope. Figure 8-9 helps illustrate the other fundamental weaknesses of the

waterfall process.

Figure 8-9. A strict waterfall process

At a high level, a waterfall process involves only three significant iterations:

•	
The first delivery of the specifications by the stakeholders

•	
The delivery of the UX/UI design requirements

•	
The delivery of the product by software engineering

Though minor iterations with feedback occur within the confines of each of

the three stages before being handed off to the next stage, there is no feed-

back between the stages. The waterfall process cuts off each professional

domain from the others, depriving them of the benefit of feedback from each

other.

Strict Waterfall Process 
  257

<!-- PDF_VISUAL: p0275-01 -->

Figure 8-9 strict waterfall process. STAKEHOLDER SPECIFICATIONS → UX/UI DESIGN REQUIREMENTS → SOFTWARE ENGINEERING. PROGRESS AND GUIDANCE is labeled left to right; FEEDBACK AND RESULTS is shown as a general opposite arrow, but the role boxes themselves are connected by forward-only handoffs.

<!-- PDF_PAGE: 276 -->

# PDF p. 276

A waterfall process also makes it so the project has only two significant

opportunities for course correction:

•	
When the UX/UI designers attempt to translate the specifications into design

requirements

•	
When the software engineers attempt to turn the design requirements and

specifications into working software

But these two course corrections are hobbled by the inability to consult the

other professional domains and by the apparent need to adhere as closely

as possible to the inaccurate early specifications and requirements. At each

stage the teams are sure to find errors in the materials they’re handed and

be compelled to address previously unknown issues. But since the errors are

enshrined in unchangeable specifications and requirements (or, in the case

of client-vendor situations, in a contract), they tend to go uncorrected. And

since people from the other professional disciplines are mostly unavailable

when unknowns are encountered, decisions arising from those unknowns

must be made without the benefit of advice from the UX and business per-

spectives. The software engineers end up making a lot of business and UX

design decisions under pressure without advice, and without permission to

exercise thoughtful creative latitude.

If you’re forced to use a waterfall process, the inherent weaknesses of the

approach will trouble your progress and weaken your results. Sorry! You do,

however, have some limited control and opportunities to make things go a

little more smoothly.

Allow discretion and latitude down the line

It will be helpful if everyone involved (especially the stakeholders) can be

made to understand the inherent weaknesses of specifications, require-

ments, and designs formulated up front before development begins. If speci-

fications and design requirements can be treated as well-reasoned guidance

rather than sacrosanct marching orders, a degree of latitude is opened to the

UX/UI designers and software engineers to make thoughtful decisions based

on the guidance and the actual realities of the project as they emerge. The

UX/UI design team must have the discretion to change and improve upon the

specifications set out by the stakeholders, and the software engineering team

must have the discretion to improve upon the design requirements and the

specifications.

258 
  Chapter 8: The Iterative Development Process

<!-- PDF_PAGE: 277 -->

# PDF p. 277

One simple way of providing latitude is to change how you name documen-

tation. Rather than “requirements” or “specifications,” the early stages of a

waterfall process might produce “guidelines” or “recommendations.” These

documents, being produced so early in the project, will be based largely on

assumptions, so it’s also very helpful to identify those assumptions and

include them in the documentation. This will give the team reading the docu-

mentation a better understanding of what’s firm and what’s uncertain.

Don’t segregate the professional disciplines

Waterfall processes typically require business requirements and specifica-

tions to be built first, then design requirements, and then a working product.

The business requirements and specifications are apparently the domain of

businesspeople, design requirements the domain of designers, and develop-

ment the domain of software engineers. This means there’s a tendency to

assign only businesspeople to the first stage, only designers to the second,

and only engineers to the third. But there’s nothing in the demands of a

strict waterfall process that requires this segregation of professional dis-

ciplines. When building the business requirements, involve the input of

designers and software engineers; when building the design requirements,

assign someone with software engineering experience to the team; and

when development begins, do your utmost to ensure that at least design, if

not also business, is actively involved. In the end, you’ll still have produced

the required sequence of major deliverables, but they’ll be better for having

benefited from rounder professional guidance.

It might seem that if this can be achieved that one is no longer using a water-

fall process, but the other major weaknesses of the waterfall process are

still present. Large amounts of time, money, and resources are still being

expended in wastefully extensive upfront specification and design processes,

depriving the development stage of the best measure of resources. Even if

all of the disciplines are participating all along the way, this deprivation of

resources from development will mean the number of significant iterations

will be drastically reduced. This reduces feedback and the frequency of

course corrections, increasing the frequency and severity of deviations and

errors.

Strict Waterfall Process 
  259

<!-- PDF_PAGE: 278 -->

# PDF p. 278

Allow the time and budget for major changes after the first delivery

If you’re using a waterfall process, you should be forewarned that the first

delivery by the engineering team is probably going to be far off the mark.

If the budget and schedule were based on the presumption that the speci-

fications and design requirements were perfect blueprints for the product

and the first delivery would therefore also be perfect, you’re in big trouble.

Anticipating early failure—in fact, not considering it failure in the first

place—and reserving a large amount of time and budget for continued

development after the first delivery will permit you the opportunity to fix

what’s broken in a more relaxed atmosphere. This is essentially a backwards

way of circumventing the waterfall process by creating budgetary and sched-

ule room for additional major iterations that benefit from the feedback aris-

ing from the first and each subsequent delivery.

The more time and money you hold back for after the first delivery, the

healthier you make the development stage. Holding back money and time

will effectively reduce the scale of the first delivery, making it a smaller iter-

ation. Once that delivery drops, you’ll have an opportunity to solicit feedback

from stakeholders, and hopefully designers and even users as well. Based on

this input, you can free up another portion of the reserve of budget and time

for a second iteration, and then a third, and so on. But again, the other weak-

nesses of the waterfall process will still limit you, despite this sleight of hand.

Any resources consumed in substantial upfront specification and design

efforts will be unavailable to you for iterations in the development stage, and

it might take some effort to convince stakeholders to interpret the deliveries

as successive iterations instead of as a string of failed deliveries.

If you manage to make room for iterations following the first delivery, make

sure you’re also set up to get good feedback against the early iterations. For

reasons that have never made much sense to us, a lot of companies plan to

do the user testing on a product only after it’s been built, when the feedback

is only of academic value and can’t improve the product. Bringing that user

feedback as far forward in the project as possible will give it a greater oppor-

tunity to positively affect the success of the project.

260 
  Chapter 8: The Iterative Development Process

<!-- PDF_PAGE: 279 -->

# PDF p. 279

Rush the first two stages

This is a trick with which you can effectively cram a more ideal process into

the form of a waterfall process. It’s absolutely guaranteed that specifications

and design requirements built up front are going to be full of errors and omis-

sions. This will be true whether you spend six months or six days on them.

So why not spend six days on them? Specifications and design deliverables,

especially those built to satisfy bureaucratic or regulatory requirements, typi-

cally get a cursory look-over to see if they’re credible, and are then stuffed

in a drawer or put on a shelf, never to be looked at again. Try to get your

stakeholders to acknowledge the weaknesses of too much upfront planning

and design and to secure their willingness to participate in a more dynamic

process. Then you can spend only as much time on the first two stages as is

required to satisfy the cursory review and to do the proper, restrained amount

of planning. This will give you the time, money, and prerogative to have more

frequent feedback within the scope of the development stage.

Iteration in a Big Design Up Front (BDUF) Process

It can be a bit difficult to distinguish between BDUF and waterfall. Both tend to

require that a significant portion of the time and budget be spent on upfront

planning and design. However, an important distinction between the two is

that BDUF acknowledges that the professional domains shouldn’t be segre-

gated. Since the upfront design is just “big” and not “wholly comprehensive,”

some UX/UI design resources are made available during the development stage.

It also inherently acknowledges that the design requirements arising out of the

second stage will be imperfect, necessitating the availability of design resources

during development to participate in their refinement. A BDUF process dia-

gram would look something like what’s shown in Figure 8-10.

Figure 8-10. A Big Design Up 
Front design process

Iteration in a Big Design Up Front (BDUF) Process 
  261

<!-- PDF_VISUAL: p0279-01 -->

Figure 8-10 Big Design Up Front. STAKEHOLDER SPECIFICATIONS → UX/UI DESIGN REQUIREMENTS → SOFTWARE ENGINEERING. Only SOFTWARE ENGINEERING and its attached DESIGN SUPPORT are grouped inside the DEVELOPMENT STAGE. Circular feedback connects those last two boxes, rather than looping back between the two completed upstream handoffs.

<!-- PDF_PAGE: 280 -->

# PDF p. 280

This is far from ideal, but it’s a huge step in the right direction. Besides build-

ing in the critical acknowledgement of the need for ongoing design during the

development stage, it also allows for a limited amount of cross-disciplinary

feedback. The software engineers will be using an iterative process to keep

progress moving, and now each iteration can benefit from guidance given by

UX/UI designers to the previous iteration. Unforeseen issues and unknowns

uncovered during the development stage (most of which will have UX/UI

design implications) can be addressed with the benefit of some support by

designers, rather than requiring the software engineers to hash it out on

their own.

But BDUF nevertheless suffers from many of the same problems as waterfall.

Although design might be less segregated from the development stage, stake-

holders are still often left siloed into the first stage rather than brought in to

participate in the development stage. The emphasis on big upfront design

also means that resources that ought to be available to the development

stage are consumed before development has a chance to begin. The degree

of feedback is also unduly limited in BDUF, and like waterfall, it tends to sug-

gest that specifications and design requirements can be treated as nearly

perfect for the purposes of scheduling and budgeting. This all adds up to the

concentration of a great amount of risk in the development stage, since it’s

still left to absorb all of the unknown and uncertainty in a setting of limited

resources and unrealistic expectations.

Because the problems with BDUF are just lesser versions of those in water-

fall processes, the advice for mitigating the problems is the same. The more

feedback across disciplines that can be forced in, the more the weakness of

upfront planning is acknowledged and the more room for iteration that can

be made; the smaller the big upfront design can be made, the closer you get

to a more effective process and a more successful project.

262 
  Chapter 8: The Iterative Development Process
