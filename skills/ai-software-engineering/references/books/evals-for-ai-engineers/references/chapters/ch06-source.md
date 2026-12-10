# Evaluating Multi-Turn Conversations

<!-- PDF_PAGE: 162 -->

# PDF p. 162

Chapter 6. Evaluating Multi-
Turn Conversations

Until now, we have focused on evaluating interactions
where the user sends one message and the agent sends
one response back. We call that a single-turn interaction,
meaning one exchange between the user and the agent.
Many applications involve multi-turn conversations, where
the user and agent go back and forth multiple times. Each
exchange (one user message and the agent's response) is a
turn. A full conversation from start to finish is a session.
In multi-turn conversations, the agent has to maintain
context across turns, follow instructions over time, and
respond coherently as the conversation develops. This
creates new evaluation challenges that single-turn methods
do not cover.
In this chapter, you will learn:
    How to evaluate at the session, turn, and coherence
    levels
    When to isolate failures as single-turn problems versus
    genuinely multi-turn issues
    How to use perturbation testing to probe robustness
    How to build session-level evaluators before investing in
    turn-level analysis

The core evaluation lifecycle, Analyze-Measure-Improve
(Figure 1-2), still applies, and the key principles from
previous chapters still hold. We begin with qualitative error

<!-- PDF_PAGE: 163 -->

# PDF p. 163

analysis. We favor simple, often binary evaluation criteria.
But multi-turn interactions add complexity in what we
measure and how we collect meaningful evaluation data.
Multi-turn is also where otherwise strong models tend to fall
apart. Laban et al. (2025) ran over 200,000 simulated
conversations against several of the leading LLMs (both
commercial ones like GPT-4 and open source ones like
Llama) on six different tasks, including coding, math word
problems, and summarization. They compared two setups
for each task: the single-turn setup, where the user gives all
the information at once, and the multi-turn setup, where the
user drips out the same information over several messages.
Accuracy dropped by an average of 39% in the multi-turn
setup. The interesting finding is why. The authors split the
drop into two parts: a small decline in the model's raw
ability (the model is still roughly as smart as it was in single-
turn) and a much larger increase in unreliability. What they
mean by unreliability is that the model tends to make an
early guess after the first user message, commit to it, and
then fail to revise that guess when the user provides new
information in later messages. Once the model is on the
wrong track, it stays there. This is worth keeping in mind:
when multi-turn conversations in our own agents break
down, it is usually not that the underlying model got worse.
It is that the model committed to an answer too early and
never came back to fix it.


Evaluating at Different Levels
Multi-turn evaluation operates at three distinct levels. These
levels are not mutually exclusive. Rather, they give us
different lenses on the same conversation. In practice, they
form a drill-down workflow: we start broad at the session

<!-- PDF_PAGE: 164 -->

# PDF p. 164

level, then narrow into specific turns and coherence issues
when we find failures. Figure 6-1 shows how the three levels
fit together.




Figure 6-1. The three levels of multi-turn evaluation, starting at the session level, then drilling into
                          turns and coherence when failures are found


Session Level
At the session level, we ask whether the full conversation
achieves the user's intended goal. This assessment is often
binary (pass or fail) and gives us a high-level view of system
effectiveness.1 For example, if a peer feedback assistant
ends a session without eliciting any useful feedback from
the user, we might mark the entire session as a failure, even

### Visual source notes

Drill-down: check goal achievement at session level, locate the failing response at turn level, diagnose use of cross-turn context at the coherence level.

[Original PDF p. 164 — figure-p0164-01 no Drive](https://drive.google.com/file/d/1ZP-1zNFM-oNcBlKK3PIJEB9DbHlgf-nq/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0164-01.png`

<!-- PDF_PAGE: 165 -->

# PDF p. 165

if individual turns were well formed. The overall task was not
accomplished.
Session-level evaluation is where we recommend starting. It
provides the broadest performance signal with the least
overhead, and it directly answers the question that matters
most: did the system do what the user needed?


                                     TIP
   Start with session-level evaluation and resist the urge to score every
   turn. A single Pass/Fail label per conversation tells you how often the
   system works. Turn-level analysis comes later, only for sessions that
   have already been flagged as failures.




Turn Level
Turn-level evaluation is a diagnostic tool, not a primary
evaluation strategy. We use it to pinpoint where things went
wrong within a session that has already been flagged as a
failure.
Once we identify a failing session, we walk through its
individual turns and ask the same questions we would in
single-turn evaluation. Is this response relevant? Is it
correct? Is the tone appropriate? The goal is to find the
specific turn where the conversation went off track, which
tells us what to fix.

Conversational Coherence and Memory
The third level focuses on properties that only emerge
across multiple turns. Within a session, we check whether
the assistant remembers what the user said earlier. Across
sessions (for applications that persist state), we examine

<!-- PDF_PAGE: 166 -->

# PDF p. 166

whether the assistant appropriately retains knowledge
through stored summaries or memory tools.
Coherence failures, where the assistant loses track of
something the user said earlier, are subtle. They often only
surface after several turns and can be difficult to catch in
standard single-turn evaluations. Common examples
include:
Forgetting stated preferences
   The user specifies a constraint early in the conversation,
   and the assistant ignores it in a later turn.

Contradicting earlier responses
   The assistant provides conflicting information across
   turns.

Losing track of the task
   In a multi-step workflow, the assistant loses context
   about which steps have been completed.

When you find a coherence failure, it's useful to distinguish
among three different causes, because each one calls for a
different fix:
Anchoring failure
   The model committed to an early answer and refused to
   update it, even when the user provided new information
   in later turns. The Laban et al. (2025) study found this is
   the most common cause of multi-turn degradation.

Context truncation
   The conversation exceeded the model's context window,
   or the application truncated earlier turns to save tokens,

<!-- PDF_PAGE: 167 -->

# PDF p. 167

so the model literally cannot see the earlier constraint.

Instruction drift
   The model followed the system prompt faithfully in early
   turns but gradually stopped adhering to it as the
   conversation grew longer; the instructions are still in the
   context, but the model's attention to them weakened.

To fix these errors, for anchoring failures, prompting
strategies can help (e.g., "Before answering, reread all user
constraints stated so far"); for context truncation,
architectural changes are needed (summarization of earlier
turns, or a memory system); for instruction drift, repeating
key instructions periodically within the conversation can
keep the model on track.
Some applications maintain state across sessions, not just
within a single conversation. For example, a personal
assistant might remember that a user prefers morning
meetings, dislikes seafood, or has an upcoming deadline.
Memory systems typically store facts as summaries or key-
value (KV) pairs and inject them into the context at the start
of each new session.
We will not cover how to implement memory systems here,
but here is how to think about evaluating them. Memory
evaluation breaks down into four questions:
Storage
   When the user states a new fact (e.g., "I prefer morning
   meetings"), does the system save it? You can test this by
   stating a preference in one session and checking whether
   the memory store contains it afterward.

Retrieval

<!-- PDF_PAGE: 168 -->

# PDF p. 168

When a new session starts, does the system retrieve the right facts for the current context? For example, if the user asks about scheduling, the system should retrieve the morning-meeting preference but not unrelated facts about food preferences.

## Update

When the user contradicts a stored fact (e.g., "Actually, afternoons work better now"), does the system update the old fact or keep both? For example, a user who said "I'm vegetarian" six months ago and then said "I've started eating fish" should not still be getting vegetarian recommendations.

## Staleness

Does the system apply facts that are no longer relevant? A stored fact about a user's address may become stale after they move, and the system should have a way to expire or reconfirm old facts.

For each question, you can write targeted test cases: set a fact in one session, modify or contradict it in a second session, and check the system's behavior in a third session. The evaluation structure is similar to retrieval evaluation (covered in Chapter 7), where you check whether the right information is surfaced at the right time.

## Practical Strategies for Multi-Turn Evaluation

The rest of this section covers collecting traces, isolating failures, defining session-level success, user simulators, stratifying by conversation length, and perturbation testing.

<!-- PDF_PAGE: 169 -->

# PDF p. 169

## Collecting Traces

We begin by collecting an initial dataset of multi-turn traces. A lightweight chat interface is often enough. T eam members simulate user behavior and engage in 10 to 15 tasks each, trying out different intents and personas. With just a few participants, we can quickly gather 100 or more diverse traces. We then manually review these conversations, collecting examples of both successes and failures, and asking the basic questions you would ask of any trace: whether the assistant accomplished the user's goal, whether it followed instructions throughout, and where things went wrong if they did.

## Isolating Failures

When we find failures in multi-turn traces, a critical first step is determining whether the failure is actually multi-turn in nature. Many failures that surface during a conversation are, at their core, single-turn problems. Drawing this distinction saves significant debugging effort. The technique is straightforward: take the failing turn and try to reproduce the issue with a single-turn prompt that includes all the relevant context. Example 6-1 shows a case where a shopping assistant gives incorrect information on the second turn of a conversation.

Example 6-1. A multi-turn failure that reduces to a single-turn problem

User: Hi, I want to know about returns. Bot: Sure, what product are you asking about? User: The X1000.

<!-- PDF_PAGE: 170 -->

# PDF p. 170

Bot: The return window for X1000 is 15 days. (Incorrect; it
 should be 30.)

We can test whether this is truly a multi-turn issue by
condensing it into a single prompt: "What is the return
window for product X1000?" If the LLM still responds with
"15 days," the failure is not caused by the conversational
context. It is a retrieval or grounding issue, and we can
debug it using the single-turn techniques from Chapters 3
and 5.
But not all failures simplify this way. Some are inherently
tied to the conversational setup, shown in Example 6-2.

 Example 6-2. A failure that is inherently multi-turn: the assistant
 forgets a stated preference
 User: I'm looking for a movie.
 Bot: Great! Any preferred genre?
 User: I love sci-fi.
 Bot: Okay, sci-fi. Any actors you like?
 User: Not particularly.
 Bot: How about The Love Llama, a heartwarming romantic
 comedy?

Here, the assistant clearly forgot the "sci-fi" constraint.2
There is no way to reproduce this as a single-turn problem
because the failure is precisely about maintaining context
across turns.
To study it systematically, we can truncate the trace before
the failing turn and sample the LLM multiple times to
observe how often it retains versus drops the user's stated
preference. We can construct a dataset of these "N-1 turn"
prompts, either by extracting prefixes from real

<!-- PDF_PAGE: 171 -->

# PDF p. 171

conversations or generating them synthetically, to test
short-term memory and consistency at scale.

Operationalizing Session-Level Success
Session-level Pass/Fail needs a concrete definition, and the
right definition depends on the application. For a customer
support bot, success might mean "the user's issue was
resolved and the user did not contact support again within
48 hours." For a coding assistant, success might mean "the
generated code passes all tests on the first attempt." For a
peer feedback assistant, success might mean "the session
produced at least two specific, actionable feedback points."
Whatever definition you choose, write it down as a rubric
and validate it with the collaborative annotation process
from Chapter 4. If your team can't agree on whether a
session passed, the definition needs more detail.

User Simulators for Generating Test Conversations
Manually simulating multi-turn conversations is slow, so
many teams use an LLM as a user simulator to generate the
user side of a conversation automatically.
The simplest setup works as follows: you write a system
prompt for a second LLM that describes a user persona and
a goal, then you run a loop where the simulator LLM
generates a user message, your agent responds, and the
simulator generates the next user message, continuing for a
fixed number of turns or until the simulator decides the goal
is met. For example, the simulator's system prompt might
say:

  You are playing the role of a first-time home buyer.
  Your goal: find a 3-bedroom house under $500k near downtown.
  You are impatient and tend to change your mind.

### Original PDF monospaced lines

```text
You are playing the role of a first-time home buyer.
Your goal: find a 3-bedroom house under $500k near downtown.
You are impatient and tend to change your mind.
```

<!-- PDF_PAGE: 172 -->

# PDF p. 172

On each turn, respond as this user would.
 If the assistant has fully addressed your request, respond with
 [DONE].


You can generate many different conversations by varying
the persona (e.g., budget, location, personality, level of
domain knowledge) and the goal (e.g., simple lookup, multi-
step request, complaint, ambiguous question). To get
diverse behavior, vary the user's communication style
across runs: some personas should be terse, some verbose,
some confrontational, and some should change their mind
mid-conversation.
More sophisticated approaches automate the persona
generation itself. For example, AgentInstruct (Mitra et al.
2024) uses a pipeline where one LLM generates persona-
goal pairs, a second LLM plays the user role with that
persona, and a third LLM evaluates the resulting
conversation, producing thousands of diverse multi-turn
interactions without manual prompt writing. LMSYS's
Chatbot Arena (Chiang et al. 2024) takes a different
approach: it collects real human conversations at scale and
uses them to calibrate what realistic user behavior looks
like, which can inform how you design your synthetic
personas.
User simulators are useful for generating a large volume of
multi-turn traces quickly, but they have an important
limitation: LLM-generated user behavior tends to be more
consistent and cooperative than real user behavior. Real
users make typos, ignore the bot's questions, change topics
abruptly, and express frustration in ways that are hard to
simulate. Simulators also tend to produce conversations
that are shorter and more goal-directed than real sessions,
which means they can miss the long-tail failures that only
show up in extended, meandering interactions. Use

### Original PDF monospaced lines

```text
On each turn, respond as this user would.
If the assistant has fully addressed your request, respond with
[DONE].
```

<!-- PDF_PAGE: 173 -->

# PDF p. 173

simulators to build initial coverage, but always validate
against real user traces when they're available.

Stratifying by Conversation Length
We have found that failures often correlate with
conversation length; that is, an agent that works well in
short conversations may stop working as context
accumulates (e.g., 8 or 10 turns in). When building your test
set, include conversations of varying lengths, stratify into
buckets (e.g., 2 to 4 turns, 5 to 9 turns, 10 or more turns),
and report success rates separately for each bucket. If
success rates drop sharply at a specific length, that tells you
where to focus debugging, and whether the issue is context
truncation, instruction drift, or something else.

Perturbation Testing
Once we have a set of multi-turn traces that pass (the agent
handles them correctly), we can test how robust the agent is
by making small, deliberate changes to those traces and
checking whether the agent still handles them. This is
perturbation testing: we take a passing conversation,
modify one thing, and see if the agent breaks.
The kinds of modifications we can try include:
Changing the user's goal midconversation
   Starting from Example 6-2, we could insert, "Actually, my
   partner hates sci-fi. Can we do a thriller instead?" after
   the user originally asked for sci-fi. If the agent still
   recommends sci-fi, it has failed to update its
   understanding.

Adding ambiguity

<!-- PDF_PAGE: 174 -->

# PDF p. 174

We can rephrase a clear user message to be vague or underspecified, and see whether the agent asks for clarification or guesses incorrectly.

## Contradicting the agent

If the agent suggests something, we can have the user say "no, that's wrong" and check whether the agent corrects course or doubles down.

Perturbation testing is useful because it generates failing traces from known-good ones without waiting for production failures to occur. It is especially good at catching brittleness: an agent that works on the exact conversations in its test set but fails when anything changes slightly.

| NOTE                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Perturbation testing is philosophically similar to adversarial robustness testing in the ML literature. While the two overlap, there are differences: adversarial testing tries to break the system with worst-case inputs, while perturbation testing applies naturalistic variations (the kinds of changes real users actually make) to passing conversations. Both are valuable, but perturbation testing is easier to get started with because the perturbations come from realistic user behavior rather than adversarial optimization. |

One useful metric to track over time is a brittleness score: for each passing trace, count how many perturbations it takes to make the agent fail, then report the median across traces. An agent with a median brittleness score of 1 (one small change breaks it) is much more fragile than one with a score of 5. You can track the brittleness score across releases to see whether the agent is getting more or less robust.

<!-- PDF_PAGE: 175 -->

# PDF p. 175

## Automated Evaluation of Multi-Turn Traces

Once we have identified clear failure types through manual

review, we can build automated evaluators using the same techniques from Chapter 5. These may be LLM-as-judge models, programmatic filters, or a hybrid of both. The key question is what level to evaluate at. For most systems, we recommend starting with session-level evaluators. A session-level LLM-as-judge receives the full conversation and issues a Pass/Fail verdict on whether the user's goal was met. This is the highest-leverage evaluator to build first because it directly measures what matters. Turn-level evaluators are useful for specific, well-defined

failure modes. For example:

- A programmatic check that verifies the assistant never contradicts information it provided in a previous turn
- An LLM-as-judge that evaluates whether each tool call in the conversation was justified by the preceding user message
- A coherence check that extracts user-stated constraints and verifies they are respected in the assistant's final recommendation

Not every evaluator needs to assess every turn. In fact, for many systems, we only need turn-level analysis when debugging specific paths. Session-level evaluation provides a broader performance signal with less overhead.

## Common Pitfalls

There are several pitfalls specific to multi-turn evaluation to watch for:

<!-- PDF_PAGE: 176 -->

# PDF p. 176

## Failures that correlate with conversation length

Many systems behave well in the first two or three turns but then degrade. They may forget context, ignore instructions, or contradict earlier responses. Our test sets should include conversations of varying lengths to detect these position-dependent failures. If we only test short conversations, we will miss problems that real users encounter in longer sessions.

## Overinvesting in turn-level evaluation

It is tempting to build evaluators for every turn in a conversation, but this quickly becomes expensive and noisy. Most of the signal comes from session-level evaluation. We reserve granular analysis for focused debugging: identify failing sessions first, then drill into a handful of representative traces to find root causes.

## Confusing multi-turn failures with single-turn failures

As illustrated in Example 6-1, many failures that appear during multi-turn conversations are actually single-turn problems in disguise. Always attempt to isolate the failure before building multi-turn-specific evaluators. This avoids overengineering solutions for problems that have simpler fixes.

## Putting It Together

Here is a workflow for evaluating multi-turn conversations:

1. Define session-level success concretely (write it as a rubric).

<!-- PDF_PAGE: 177 -->

# PDF p. 177

2. Collect traces, either from production logs, manual simulation, or user simulators.
3. Stratify by conversation length and report success rates per bucket.
4. For failing sessions, diagnose whether the failure is anchoring, context truncation, or instruction drift.
5. Isolate each failure to determine whether it's truly multiturn or a single-turn problem in disguise.
6. Use perturbation testing to check the robustness of passing conversations.
7. Build session-level automated evaluators first; add turnlevel evaluators only for specific, well-defined failure modes.

In the next chapter, we turn to evaluating a specific architecture that introduces its own set of challenges: RAG.

1 As discussed in Chapters 3 and 4, binary labels force a clear definition of success. Over time, a single Fail category can be split into more specific failure modes.

2 In practice, it can take 10 or more turns to run into such an egregious error. These errors are also more likely with nonfrontier or smaller LLMs.

[OceanofPDF.com](https://oceanofpdf.com/)
