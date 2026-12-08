# LLMs and Evaluation Basics

<!-- PDF_PAGE: 40 -->

# PDF p. 40

## Chapter 2. LLMs and Evaluation Basics

In Chapter 1, we introduced evaluation and its role. Before we can evaluate, we need something to evaluate. This chapter walks through building a first application and understanding its moving parts.

In this chapter, you will learn:

- How to build a simple LLM agent from a single API call
- The components of LLM agents, from single calls to complex agent loops
- How to write initial prompts
- The two main evaluation modes we use throughout this book:

## Absolute evaluation

Judging whether one configuration (e.g., a specific prompt, model, or tool setup) is correct enough to ship

## Comparative evaluation

Comparing multiple options (A/B tests, pairwise, ranking, leaderboards) to decide which is better

By the end of this chapter, you will have a clear mental model of what makes up an LLM agent and some of the types of evaluation you might do for your application.

<!-- PDF_PAGE: 41 -->

# PDF p. 41

Components of LLM Agents
In Chapter 1, we defined an LLM agent broadly: it takes
input, calls a language model one or more times, possibly
invokes tools or retrieves documents, and produces output.
This section walks through the components that make up an
agent, from the simplest case to the most complex.
The word "agent" sometimes implies autonomy or multi-
step reasoning, but we use it to cover the full range. A
single LLM call with no tools is an agent (the degenerate
case). A chatbot that maintains conversation history is an
agent. A system that calls five tools in a loop to complete a
task is also an agent. What changes across these examples
is the number of components and how they are wired
together.
We cover the components in increasing order of complexity.
Each component brings new capabilities, and each comes
with its own failure modes to watch for.
One design choice applies to all of these components: how
much autonomy to give the agent. At one end, you can
constrain the agent to a fixed sequence of steps with no
discretion. At the other, you can let the agent decide what
to do at each turn, including which tools to call and when to
stop. More autonomy makes the agent more flexible, but
also harder to evaluate, because the space of possible
behaviors grows with each decision the agent can make.
The right level of autonomy depends on the task and the
cost of errors; it's good to decide this early, because it
affects what you need to evaluate.
Before diving into the components, here is how we interact
with LLMs programmatically. All the code examples in this
chapter use LiteLLM, a popular Python library that provides
a unified interface for calling different LLM APIs (OpenAI,

<!-- PDF_PAGE: 42 -->

# PDF p. 42

Anthropic, Google Gemini, and others) with consistent
syntax.1
LLM APIs expect input as a list of message objects, where
each message has two fields: role and content. The role
field specifies who is speaking and can be one of four
values:
system
   Sets the overall behavior and context for the assistant
   (e.g., "You are a helpful assistant that summarizes
   emails"). This is optional but helps establish consistent
   behavior across requests.

user
   Represents input from the human or application making
   the request. This is where you provide the actual task or
   query.

assistant
   Represents previous responses from the LLM. You include
   these when maintaining conversation history across
   multiple turns.

tool
   Used to pass the results of a tool invocation back to the
   LLM. As of 2026, every major provider's API (OpenAI,
   Anthropic, Google, Mistral, Cohere, and others) supports
   the tool role. We discuss tool calling later in this chapter.

For a single request, you typically send a list with one or two
messages: an optional system message to set context, and
a user message with your query. For multi-turn

<!-- PDF_PAGE: 43 -->

# PDF p. 43

conversations, you append each exchange to the list as
alternating user and assistant messages.
When debugging conversation issues, check that user and
assistant messages alternate correctly. Mismatched roles
are a common source of errors.
To make each component concrete, we use a running
example throughout this chapter: imagine you are building a
simple email summarizer for your organization. It takes an
incoming email and produces a short summary that includes
the sender's name and their key requests.

Single LLM Call
The simplest case is a single call to a model. You provide an
input prompt, the model generates a response, and that
response is passed back to the user or to the next stage of
the system. No tools, no retrieval, no memory, no loops. Just
one prompt in, one response out.
For the email summarizer, this could be one prompt that
takes the body of an email and asks the model to extract
the sender's name and summarize the requests. In code, a
single-step call might look like this:

  from litellm import completion

  response = completion(
      model="gpt-4o-2024-08-06",
      messages=[
           {
              "role": "system",
              "content": "You are an assistant that summarizes
  emails."
           },
           {
              "role": "user",
              "content": "Extract the sender's name and summarize "
                        "the key requests:\n\n" + email_text

### Original PDF monospaced lines

```text
response   = completion  (
     model ="gpt-4o-2024-08-06"    ,
     messages = [
        {
              "role"  : "system"  ,
              "content"  :  "You are an assistant that summarizes
emails."
        },
        {
              "role"  : "user" ,
              "content"  :  "Extract the sender's name and summarize "
                          "the key requests:    \n\n " +  email_text
```

<!-- PDF_PAGE: 44 -->

# PDF p. 44

```
} ] ) print(response["choices"][0]["message"]["content"]) # Example output: # "Sender: Alice Johnson #  Key requests: #  - Reset her account password #  - Verify email on file"
```

One thing to keep in mind: with the default temperature setting (usually above 0), LLM outputs are nondeterministic. The same input can produce different outputs on each run. When evaluating, either set temperature=0 for reproducibility or run multiple samples and report confidence intervals. We cover this in more detail in Chapter 5. Single LLM calls like this are a natural starting point when building applications. But modern applications often combine additional components, e.g., retrieval to bring in related messages, tools to query internal systems, or agent loops that coordinate multiple steps. Each component brings new capabilities, but also introduces its own potential failure modes.

## Conversations

Many applications don't stop at a single request-response exchange. They allow the user and the model to interact over multiple turns. This conversational setting is what most people associate with chatbots, customer support assistants, or copilots. In our email example, instead of just producing a summary given a single user message, the system could support follow-up questions:

### Original PDF monospaced lines

```text
        }
    ]
)
```

```text
print (response  ["choices"  ][0][ "message"  ]["content"  ])
# Example output:
# "Sender: Alice Johnson
#  Key requests:
#  - Reset her account password
#  - Verify email on file"
```

<!-- PDF_PAGE: 45 -->

# PDF p. 45

```
User: Summarize the email.
Assistant: Sender: Alice Johnson. Key requests: reset her account
        password; verify email on file.
User: Does she mention her preferred contact method?
Assistant: Yes. She asks to be contacted by phone.
```

Technically, a conversation is just a series of LLM calls where the prompt includes the full dialogue history (or at least the recent turns). Here is a minimal illustration:

```
from litellm import completion messages = [ { "role": "system", "content": ("You are an assistant that summarizes and " "answers questions about emails.") }, {"role": "user", "content": "Summarize this email: \n\n " + email_text} ] response1 = completion(model="gpt-4o-2024-08-06", messages=messages) print(response1["choices"][0]["message"]["content"]) # "Sender: Alice Johnson. Key requests: reset her account password; #  verify email on file." # Add the model's reply to the conversation and continue messages.append({ "role": "assistant", "content": response1["choices"][0]["message"]["content"] }) messages.append({ "role": "user", "content": "Does she mention her preferred contact method?" }) response2 = completion(model="gpt-4o-2024-08-06", messages=messages) print(response2["choices"][0]["message"]["content"]) # "Yes. She asks to be contacted by phone."
```

### Original PDF monospaced lines

```text
messages   = [
    {
          "role" : "system"  ,
          "content" : ( "You are an assistant that summarizes and "
                        "answers questions about emails."       )
    },
    { "role" :  "user" , "content"  : "Summarize this email:     \n\n " +
email_text  }
]
```

```text
response1   = completion  ( model ="gpt-4o-2024-08-06"    ,
messages  =messages )
print (response1  ["choices"  ][0 ]["message"  ]["content"  ])
# "Sender: Alice Johnson. Key requests: reset her account
password;
#  verify email on file."
```

```text
# Add the model's reply to the conversation and continue
messages  .append ({
     "role" : "assistant"   ,
     "content"  : response1  ["choices"  ][0][ "message"  ]["content"  ]
})
messages  .append ({
     "role" : "user"  ,
     "content"  : "Does she mention her preferred contact method?"
})
```

```text
response2   = completion  ( model ="gpt-4o-2024-08-06"    ,
messages  =messages )
print (response2  ["choices"  ][0 ]["message"  ]["content"  ])
# "Yes. She asks to be contacted by phone."
```

<!-- PDF_PAGE: 46 -->

# PDF p. 46

Conversation brings the system closer to how people naturally interact with assistants. But it also introduces new design choices: how much dialogue history to keep, how to manage context length, and how to ensure consistency across turns. These are all aspects we will return to when we discuss evaluation.

## Retrieval

Sometimes, the LLM needs background knowledge that isn't in the immediate input. Retrieval-augmented generation (RAG) is a common pattern: the system searches a knowledge base or document store, pulls in relevant passages, and then gives both the query and the retrieved context to the model. In the email summarizer, retrieval might bring in prior messages from the same sender or related support tickets. That way, the model can understand the new message in light of past correspondence, for example, recognizing that "I still can't log in" refers to an ongoing password reset issue. There are two common approaches to retrieval:

## Keyword-based methods

These rank documents by how many words they share with the query. The standard algorithm is BM25 (Robertson and Zaragoza 2009), a classic keywordmatching method from information retrieval that has been around since the 1990s and still works well. Keyword methods are fast and effective when the terminology is stable, but they miss anything that is phrased differently from the query.

## Embedding-based methods

<!-- PDF_PAGE: 47 -->

# PDF p. 47

These turn each piece of text (the query and each document) into a list of numbers called an embedding, where similar meanings map to similar lists of numbers. Ranking is then done by comparing the numbers, which lets the system match meaning even when wording differs (e.g., "reset my login" versus "can't sign in").

A typical retrieval flow has two steps: (1) search for relevant items, then (2) insert those items into the LLM prompt. Here is an example:

```
# Small archive of past support emails past_emails = [ "Ticket #4521: Please reset my password. I cannot log in.", "Ticket #4605: Could you verify my email address on file?", "Ticket #4710: I need help updating my phone number." ] # Embedding-based retrieval from litellm import embedding, completion import numpy as np # Cosine similarity scores two embedding vectors from -1 (opposite) # to 1 (identical). Higher means the two pieces of text are closer # in meaning. def cosine_similarity(a, b): return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)) corpus_response = embedding( model="text-embedding-3-small", input=past_emails ) corpus_embeddings = [item["embedding"] for item in corpus_response["data"]] query_response = embedding( model="text-embedding-3-small", input=email_text ) query_embedding = query_response["data"][0]["embedding"] scores = [cosine_similarity(query_embedding, e) for e in
```

### Original PDF monospaced lines

```text
# Small archive of past support emails
past_emails   =  [
     "Ticket #4521: Please reset my password. I cannot log in."           ,
     "Ticket #4605: Could you verify my email address on file?"           ,
     "Ticket #4710: I need help updating my phone number."
]
```

```text
# Embedding-based retrieval
from  litellm   import  embedding  , completion
import  numpy   as np
```

```text
# Cosine similarity scores two embedding vectors from -1
(opposite)
# to 1 (identical). Higher means the two pieces of text are
closer
# in meaning.
def  cosine_similarity   (a , b):
     return  np .dot( a, b)  / (np .linalg .norm (a ) * np .linalg .norm (b ))
```

```text
corpus_response    =  embedding (
     model ="text-embedding-3-small"     ,
     input =past_emails
)
corpus_embeddings     = [item ["embedding"  ]  for  item  in
corpus_response   ["data" ]]
```

```text
query_response    = embedding  (
     model ="text-embedding-3-small"     ,
     input =email_text
)
query_embedding    =  query_response  [ "data" ][0][ "embedding"  ]
scores  =  [cosine_similarity   ( query_embedding   , e)  for e  in
```

<!-- PDF_PAGE: 48 -->

# PDF p. 48

corpus_embeddings]
 retrieved = past_emails[int(np.argmax(scores))]

 # Combine retrieved context with the new email
 messages = [
     {
         "role": "system",
         "content": "You are an assistant that summarizes emails
 with "
                     "context."
     },
     {
         "role": "user",
         "content": (f"Email:\n{email_text}\n\n"
                     f"Related past email:\n{retrieved}")
     }
 ]

 response = completion(model="gpt-4o-2024-08-06",
 messages=messages)
 print(response["choices"][0]["message"]["content"])
 # Example output:
 # "Sender: Alice Johnson.
 # Key requests: reset her account password and confirm contact
 information.
 # Context: this continues a previous unresolved login issue."


Keyword-based retrieval could be swapped in here using a
library like whoosh or elasticsearch, returning the top
BM25 match instead of computing embeddings.
Whichever method you choose, retrieval changes the
system's behavior: the quality of the output now depends
both on what gets retrieved and on how the model uses it.
These are issues we return to when we discuss RAG
evaluation in Chapter 7.

Tools
Some tasks are better handled by software than by the
model itself. Think about doing exact math, pulling
information from a system of record, or reformatting

### Original PDF monospaced lines

```text
corpus_embeddings   ]
retrieved   = past_emails   [int( np.argmax ( scores ))]
```

```text
# Combine retrieved context with the new email
messages   = [
    {
          "role" : "system"  ,
          "content" :  "You are an assistant that summarizes emails
with "
                        "context."
    },
    {
          "role" : "user" ,
          "content" : (f "Email:  \n{email_text  }\n\n "
                    f    "Related past email:    \n {retrieved  }")
    }
]
```

```text
response   = completion  (model = "gpt-4o-2024-08-06"   ,
messages  =messages )
print (response  ["choices"  ][0][ "message"  ]["content"  ])
# Example output:
# "Sender: Alice Johnson.
#  Key requests: reset her account password and confirm contact
information.
#  Context: this continues a previous unresolved login issue."
```

<!-- PDF_PAGE: 49 -->

# PDF p. 49

something like a date or a phone number. In these cases, it
is easier and more reliable to let the model call a tool
instead of trying to produce the result on its own.
A tool is a function that the model can call. In practice, tools
can be implemented in any language or as API endpoints;
we use Python here because our code examples are in
Python. We describe the function to the model, along with
the arguments it expects, so the model knows how to invoke
it. When the model calls the tool, our runtime executes the
function and feeds the result back into the conversation.
In the email summarizer, suppose the sender includes a
callback number like "Call me at (415) 555-9021 ext. 7". If
you want to store this in your customer relationship
management (CRM) or pass it into an automated dialer,
you'll need the number in a standard format. Rather than
relying on the model to rewrite phone numbers consistently,
you can give it access to a normalize_phone tool that
always produces the same output format:

  from litellm import completion
  import json
  import phonenumbers

  # Define the tool as a Python function
  def normalize_phone(number: str):
      parsed = phonenumbers.parse(number, "US")
      return phonenumbers.format_number(
          parsed, phonenumbers.PhoneNumberFormat.E164
      )

  # Tell the model what the tool is and how to call it
  tools = [
      {
          "type": "function",
          "function": {
              "name": "normalize_phone",
              "description": "Convert a phone number to "
                             "standardized E.164 format",
              "parameters": {

### Original PDF monospaced lines

```text
from  litellm   import  completion
import  json
import  phonenumbers
```

```text
# Define the tool as a Python function
def  normalize_phone   (number :  str):
     parsed  =  phonenumbers  .parse (number  , "US" )
     return  phonenumbers   .format_number  (
          parsed , phonenumbers   .PhoneNumberFormat   .E164
    )
```

```text
# Tell the model what the tool is and how to call it
tools  = [
    {
          "type" : "function"  ,
          "function"  : {
              "name"  : "normalize_phone"   ,
              "description"   : "Convert a phone number to "
                                "standardized E.164 format"      ,
              "parameters"   : {
```

<!-- PDF_PAGE: 50 -->

# PDF p. 50

```
"type": "object", "properties": {"number": {"type": "string"}}, "required": ["number"] } } } ] messages = [ { "role": "system", "content": "You summarize emails and may call tools when helpful." }, {"role": "user", "content": f"Summarize this email: \n\n {email_text}"} ] resp = completion(model="gpt-4o-2024-08-06", messages=messages, tools=tools) msg = resp["choices"][0]["message"] # If the model calls the tool, run it and send back the result if "tool_calls" in msg: # First, append the assistant's own message (which carries the tool_calls) messages.append(msg) for call in msg["tool_calls"]: if call["function"]["name"] == "normalize_phone": args = json.loads(call["function"]["arguments"]) result = normalize_phone(**args) messages.append({ "role": "tool", "tool_call_id": call["id"], "name": "normalize_phone", "content": json.dumps(result) }) # Continue the conversation until the model produces a final summary resp2 = completion(model="gpt-4o-2024-08-06", messages=messages, tools=tools) print(resp2["choices"][0]["message"]["content"]) # Example: # "Sender: Alice Johnson. Key requests: reset her account password. #  Preferred contact: +14155559021"
```

### Original PDF monospaced lines

```text
                   "type" :  "object" ,
                   "properties"   : {"number"  : {"type"  : "string"  }},
                   "required"  : [ "number" ]
            }
        }
    }
]
```

```text
messages   = [
    {
          "role" : "system"  ,
          "content" :  "You summarize emails and may call tools when
helpful."
    },
    { "role" :  "user" , "content"  : f "Summarize this
email: \n\n {email_text  }" }
]
```

```text
resp  = completion  ( model ="gpt-4o-2024-08-06"    , messages  =messages ,
tools =tools )
msg  = resp ["choices"  ][0 ]["message"  ]
```

```text
# If the model calls the tool, run it and send back the result
if  "tool_calls"   in  msg:
     # First, append the assistant's own message (which carries
the tool_calls)
     messages . append (msg )
     for  call  in msg ["tool_calls"  ]:
          if call ["function"  ][ "name" ] ==  "normalize_phone"   :
              args  =  json .loads (call ["function"  ]["arguments"   ])
              result   = normalize_phone   (** args )
              messages  .append ({
                   "role" :  "tool" ,
                   "tool_call_id"   : call ["id" ],
                   "name" :  "normalize_phone"   ,
                   "content"  : json .dumps ( result )
            })
```

```text
# Continue the conversation until the model produces a final
summary
resp2  =  completion  (model ="gpt-4o-2024-08-06"    , messages  =messages  ,
tools =tools )
print (resp2 ["choices"  ][ 0]["message"  ]["content"  ])
# Example:
# "Sender: Alice Johnson. Key requests: reset her account
password.
#  Preferred contact: +14155559021"
```

<!-- PDF_PAGE: 51 -->

# PDF p. 51

This approach is not limited to small utilities. In practice, applications often expose tools such as calculators, calendar lookups, search engines, or CRM APIs. These let the model handle parts of the task that require precision, data access, or integration with existing systems.

## WARNING

Tools give LLMs the ability to take actions. Always validate tool inputs and consider the security implications before allowing an LLM to call functions that modify data or external systems.

Retrieval can also be seen as a tool: instead of returning a phone number, the function returns a set of documents given a query. We treat it separately here because retrieval is such a common building block. A recent effort to make this easier is the Model Context Protocol (MCP). MCP defines a standard way for a tool server to describe available functions (including their names, arguments, and authentication requirements) and for a client to discover and call them. Instead of writing custom glue code for every service, you can point your application at an MCP server and the model immediately has a catalog of tools it can use. MCP also introduces evaluation challenges that don't arise with hardcoded tool definitions. T ool servers can add, remove, or change their schemas between calls, so an agent that worked yesterday may break today because a tool signature changed. Permission scoping becomes important too: if an MCP server exposes 50 tools but your agent should only use 3 of them, you need to verify that the agent stays within its authorized set. We return to evaluating tool use in Chapter 8.

<!-- PDF_PAGE: 52 -->

# PDF p. 52

## Agent Loops

So far we have seen single calls, conversations, retrieval, and tools as separate components. These are all agents in the broad sense we defined in "What Is an Agent?", but they are relatively simple. The most complex pattern is an agent loop. In this pattern, the LLM receives the current state, decides what action to take, executes it, observes the result, and repeats until the task is complete. The defining feature is that the model decides each step as it goes, rather than following a predetermined sequence. In the email summarizer example, an agent loop might start by reading the new message and deciding that more context is needed. It retrieves past correspondence from the same sender, looks at the result, and then calls a tool to normalize a callback number. Only after those steps does it decide that it now has enough information to produce a final summary:

```
# Minimal sketch of an agent loop from litellm import completion messages = [ { "role": "system", "content": ("You are an agent that can retrieve past emails, " "call tools, and summarize.") }, { "role": "user", "content": f"Summarize this new email: \n\n {email_text}" } ] for step in range(10): # cap the number of steps resp = completion(model="gpt-4o-2024-08-06", messages=messages, tools=tools) msg = resp["choices"][0]["message"]
```

### Original PDF monospaced lines

```text
# Minimal sketch of an agent loop
from  litellm   import  completion
```

```text
messages   = [
    {
          "role" : "system"  ,
          "content" : ( "You are an agent that can retrieve past
emails, "
                        "call tools, and summarize."      )
    },
    {
          "role" : "user" ,
          "content" : f "Summarize this new email:     \n\n {email_text  }"
    }
]
```

```text
for  step  in range ( 10):   # cap the number of steps
     resp  = completion  (model = "gpt-4o-2024-08-06"   ,
messages  =messages ,  tools =tools )
     msg  = resp ["choices"  ][0][ "message"  ]
```

<!-- PDF_PAGE: 53 -->

# PDF p. 53

# If the model requests a tool, run it and append the result
      if "tool_calls" in msg:
          messages.append(msg) # append the assistant turn with
  tool_calls
          # (execute retrieval or tool functions here)
          messages.append({
              "role": "tool",
              "tool_call_id": msg["tool_calls"][0]["id"],
              "content": "Tool result goes here"
          })
          continue

      # If the model produces a final answer, stop
      if msg.get("content"):
          print("Final output:", msg["content"])
          break


Frameworks like LangChain, LlamaIndex, and AutoGPT wrap
this pattern with additional features such as memory,
planning strategies, and error handling. When reading blog
posts or papers about agents, it is easy to feel overwhelmed
with jargon and seemingly complex ideas. But the idea is
simple: an agent loop is just repeated LLM calls that decide,
step by step, whether to generate text, retrieve information,
call a tool, or stop when the task is complete. (Recall that
we defined "agent" broadly in "What Is an Agent?" to
include even a single LLM call; the loop pattern is the most
complex form an agent can take.)


                                   NOTE
    Agent loops can, in theory, run indefinitely if not bounded. Always
    include a maximum step count (as shown in the example with
    range(10)) and consider implementing timeouts in production
    systems.




The examples in this chapter assume a single agent, but
some applications use multiple agents that coordinate with

### Original PDF monospaced lines

```text
     # If the model requests a tool, run it and append the result
     if "tool_calls"    in  msg:
          messages .append  (msg)   # append the assistant turn with
tool_calls
          # (execute retrieval or tool functions here)
          messages .append  ({
              "role"  : "tool" ,
              "tool_call_id"   :  msg["tool_calls"   ][0][ "id" ],
              "content"  :  "Tool result goes here"
        })
          continue
```

```text
# If the model produces a final answer, stop
if  msg.get ("content"  ):
     print ("Final output:"   , msg ["content"  ])
     break
```

<!-- PDF_PAGE: 54 -->

# PDF p. 54

each other. Multi-agent architectures introduce additional
evaluation challenges, such as whether agents pass the
right information between them and whether the overall
system produces coherent results. The evaluation principles
in this book still apply; the main difference is that you need
to evaluate both individual agents and their interactions.


Fundamentals of Prompting
So far we have covered the architectural components of an
LLM agent, including single calls, conversations, retrieval,
tools, and the agent loop. Another set of fundamentals is
how to write the prompts that drive each of these
components. A good prompt is specific enough to guide the
model and consistent enough to give predictable outputs.
Over time you will refine it, but a strong starting point has a
few recurring pieces.

Prompts for Single LLM Calls
A good first draft prompt usually includes:
Role
   Tell the model who it is meant to be. This keeps it
   anchored in the right domain.

Objective
   State clearly what the task is and what success looks
   like.

Instructions
   Spell out dos and don'ts. For example, if you need three
   bullet points, say so. If quoted text should be excluded,
   make that explicit.

<!-- PDF_PAGE: 55 -->

# PDF p. 55

Context
  Provide the data the model should act on, like the email,
  the document, or any other text snippets. Without
  context, it can only guess.

Reasoning
  For harder tasks, you can ask the model to explain its
  reasoning before returning the answer. Older models
  benefit from explicit "think step by step" instructions;
  newer reasoning models (such as OpenAI's o-series or
  DeepSeek R1) generate internal chains of thought
  automatically, so adding these instructions can actually
  hurt performance by interfering with the model's own
  reasoning process.

Output format
  Describe how the answer should be structured so it's
  easy to consume downstream.

Examples
  Optional but powerful. A short input-output pair shows
  format, style, and level of detail.

Delimiters
  Use section headers, code fences, or tags to keep
  instructions, context, and examples separate.

In practice, you typically organize these elements into a
prompt template, a reusable structure with placeholders for
variable content that will be filled in at runtime. For
example, the [PASTE EMAIL TEXT HERE] placeholder would
be replaced with the actual email text when the application

<!-- PDF_PAGE: 56 -->

# PDF p. 56

runs. Using templates makes prompts easier to maintain,
debug, and version control, since you can modify specific
sections without rewriting the entire prompt each time.
Example 2-1 shows how the aforementioned elements come
together in a prompt template for our email summarizer.
Example 2-1. Prompt template for email summarizer
### Role
You are an assistant for our internal support team.

### Objective
Extract the sender's name and summarize the key requests in an
incoming email.

### Instructions
- Produce up to three concise bullet points for the requests.
- Do not include quoted text from prior threads or signatures.
- Keep the tone plain and professional.

### Context
[PASTE EMAIL TEXT HERE]

### Reasoning
Think through the steps needed to extract the sender and requests,
but return only the final formatted output.

### Output format
- Sender:
- Requests:
  -
  -
  -

### Example
Input: "My account was locked after travel. Please reset it and
call me at (415) 555-9021. – Alice Johnson"
Output:
- Sender: Alice Johnson
- Requests:
  - Reset account access
  - Call back at (415) 555-9021

Another benefit of using a template is that it makes prompts
easier to refine. Suppose you discover the model sometimes

<!-- PDF_PAGE: 57 -->

# PDF p. 57

easier to refine. Suppose you discover the model sometimes includes quoted email threads in its summaries, and you don't want the summaries to include too much information from previous emails in a thread. With a structured template, you know exactly where to fix this. Add a line in the instructions section that says, "Do not include quoted text from prior threads." Or imagine you realize the summaries don't always include a clear call to action for the support agent. You can add a new field in the format section, for example, "Next action for agent: ." Overall, instead of piling ad hoc notes into one long block, the template keeps changes organized and easy to maintain.

TIP

Store your prompt templates as separate files or configuration rather than hardcoding them. Commit them to version control, and tag or hash each version so you can trace any output back to the exact prompt that produced it. When logging traces, record the prompt version alongside the model version and input; this makes it possible to tell whether a behavior change came from a prompt edit, a model update, or a data shift.

## Retrieval Fundamentals

When implementing retrieval for your application, we recommend starting with keyword search. It is fast to set up, easy to interpret, and often a very strong baseline. With keyword methods like BM25, you can see exactly why a document was retrieved, because the query terms overlap with it. This transparency makes debugging straightforward, and in many domains with stable vocabulary (like support tickets), keyword search performs surprisingly well. Here is a toy example using the rank\_bm25 library on a small list of past support emails:

<!-- PDF_PAGE: 58 -->

# PDF p. 58

```
from rank_bm25 import BM25Okapi import numpy as np # Small archive of past emails past_emails = [ "Ticket #4521: Please reset my password. I cannot log in.", "Ticket #4605: Could you verify my email address on file?", "Ticket #4710: I need help updating my phone number." ] # Build BM25 index tokenized_corpus = [doc.lower().split() for doc in past_emails] bm25 = BM25Okapi(tokenized_corpus) query = "I still can't log in." tokenized_query = query.lower().split() # Score and select the best match scores = bm25.get_scores(tokenized_query) best_doc = past_emails[int(np.argmax(scores))] print(best_doc) # Example output: # "Ticket #4521: Please reset my password. I cannot log in."
```

This is only a toy demonstration. In practice, your corpus may be thousands of emails or tickets stored in a database, and you would use the database's own retrieval features or a dedicated search library to handle indexing and ranking. The important part is that you begin with a simple, interpretable baseline. From there, if you find it misses relevant cases, you can move on to embedding search or to hybrid search, which combines keyword and dense retrieval scores using a method like reciprocal rank fusion (RRF; Cormack et al. 2009). Hybrid search has become the default in many production RAG systems because keyword matching catches exact terms that embeddings miss, while embeddings catch semantic similarity that keywords miss. Most vector databases (e.g., Pinecone, Weaviate, and Qdrant) support hybrid search natively.

### Original PDF monospaced lines

```text
from  rank_bm25   import  BM25Okapi
import  numpy   as np
```

```text
# Small archive of past emails
past_emails   =  [
     "Ticket #4521: Please reset my password. I cannot log in."           ,
     "Ticket #4605: Could you verify my email address on file?"           ,
     "Ticket #4710: I need help updating my phone number."
]
```

```text
# Build BM25 index
tokenized_corpus    =  [doc .lower ().split ()  for  doc  in past_emails  ]
bm25  = BM25Okapi  (tokenized_corpus    )
```

```text
query  =  "I still can't log in."
tokenized_query    =  query .lower ().split ()
```

```text
# Score and select the best match
scores  =  bm25 .get_scores  (tokenized_query   )
best_doc   = past_emails  [ int(np .argmax (scores  ))]
```

```text
print (best_doc  )
# Example output:
# "Ticket #4521: Please reset my password. I cannot log in."
```

<!-- PDF_PAGE: 59 -->

# PDF p. 59

Tools and Agents
When you add tools to an application for the first time, the
main step is to describe them clearly to the model. Most
modern APIs expect a specification in the style of OpenAPI:
a function name, a short description, and a JSON schema for
its arguments. Precision matters. Write descriptions that
explain exactly what the function does, define arguments
unambiguously, and think through edge cases. For example,
if a number must be a string, say so. If the tool only works
for US phone numbers, make that explicit. The clearer the
specification, the less room there is for the model to make
mistakes while using the tool.
Here is an example tool spec for normalizing phone
numbers:

  {
    "type": "function",
    "function": {
      "name": "normalize_phone",
      "description": "Convert a phone number to standardized E.164
  format",
      "parameters": {
        "type": "object",
        "properties": {
          "number": {
            "type": "string",
            "description": "Phone number to normalize, assumed to
  be US "
                           "if no country code is provided"
          }
        },
        "required": ["number"]
      }
    }
  }


A first-pass tool prompt can reuse the same template we
developed earlier (role, objective, context, instructions,
format). The only addition is a section that lists the available

### Original PDF monospaced lines

```text
{
  "type"  : "function"  ,
  "function"  :  {
     "name" : "normalize_phone"    ,
     "description"  :  "Convert a phone number to standardized E.164
format" ,
     "parameters"  :  {
       "type" :  "object" ,
       "properties"   : {
          "number" :  {
            "type" :  "string" ,
            "description"   : "Phone number to normalize, assumed to
be US "
                              "if no country code is provided"
          }
       },
       "required"  :  ["number" ]
     }
  }
}
```

<!-- PDF_PAGE: 60 -->

# PDF p. 60

tools and explains when they should be used. For example:
"You summarize emails. You may call normalize_phone
whenever a phone number is present. Always include the
tool's result in the final summary." Combined with the tool
spec, this is enough to get a simple tool-enabled agent
running.
Once you have prompts, retrieval, and tools in place, you
can combine them into an agent. An agent is simply a
system that loops through the following cycle: the model
reasons about the current state, decides whether to act (by
calling a tool or retrieving context), observes the result, and
continues until it produces a final answer. This pattern is
often called ReAct (short for "Reason + Act"; Yao et al.
2023). Modern LLM APIs now handle much of the ReAct loop
internally; tool calling APIs automatically interleave
reasoning and action without requiring explicit ReAct
prompts. The pattern is still useful to understand, because
the underlying structure is the same. Example 2-2 shows a
ReAct-style agent prompt for our email summarizer.
Example 2-2. Agent prompt (ReAct-style) for email summarizer
### Role
You are an agent that helps summarize support emails.

### Objective
Read a new email, use retrieval and tools when helpful, and produce
a final summary for the support team.

### Instructions
- You may retrieve past tickets if needed.
- You may call `normalize_phone` when a phone number is present.
- Work step by step. At each step, decide on one action
(retrieve, call a tool, or stop with a final answer).
- After you take an Action, you will receive an Observation,
with the result. Use it to decide your next step.
- End with a final answer in the specified format.
- If the user's request is ambiguous, [choose one]:
**(a)** ask a clarifying question before proceeding;
**(b)** infer the most likely intent and continue.

<!-- PDF_PAGE: 61 -->

# PDF p. 61

### Reasoning (ReAct pattern)
Follow the Thought → Action → Observation cycle:
- **Thought:** (optional, for development) a brief statement of
what
you intend to do.
- **Action:** the tool to call, with JSON arguments.
- **Observation:** will be provided after each action.
- Repeat until you produce the final answer.

### Output format (for Final)
Final answer:
- Sender:
- Requests:
  -
  -
  -
- Phone:

### Step format example
Thought: I should check prior tickets for context.
Action: retrieve_tickets
Args: {"query": "can't log in; password reset", "sender": ""}

Observation: [{"id":"4521","text":"Please reset my password. I
cannot log in."}]

Thought: A phone number is present; I will normalize it.
Action: normalize_phone
Args: {"number": "(415) 555-9021 ext. 7"}

Observation: "+14155559021"

Thought: I have enough information to write the summary.
Final answer:
- Sender: Alice Johnson
- Requests:
  - Reset account access
  - Verify email on file
  - Call back at
  - Phone: +14155559021

One important design choice in building an agent is how
much freedom it should have. For example, if you want it to
be cautious and avoid guessing on behalf of the user,
include some instruction such as: "If anything is ambiguous,

<!-- PDF_PAGE: 62 -->

# PDF p. 62

always ask the user to clarify before proceeding." If you
want it to be more autonomous, instead say: "If anything is
ambiguous, infer the most likely intent and continue."
Making this decision explicit in the prompt will make the
agent more predictable and easier to evaluate later.


Evaluation Setups
A wide variety of evaluation setups is described in the
literature and used in practice. We can bucket them all into
two types of high-level questions: "Is this system good
enough to ship?" and "Which of these options works better?"
The first question requires absolute evaluation, or judging
whether your system meets some standard of correctness.
The second requires comparative evaluation, or deciding
which of several alternatives performs best.

Absolute Evaluation
This is where most teams start. You've built a system (say,
the email summarizer with its first draft prompt) and you
need to know if it's good enough to use. That means
defining what "good enough" actually means, then checking
whether your outputs meet that bar. In the literature,
metrics for absolute evaluation are often grouped into one
of the following:
Reference-based evaluation
  You compare the model's output against labeled data,
  often called ground truth. Depending on the task, ground
  truth might be a human-written summary, an extracted
  field (like a name or date), a classification label, or a
  structured record.

<!-- PDF_PAGE: 63 -->

# PDF p. 63

For the email summarizer, you'd prepare a dataset of emails with human-written summaries, then score each model output for exact match, overlap with the reference, or semantic similarity. This approach is appealing because it gives clear right-wrong comparisons. But it has two problems: labeled data is expensive to create, and many tasks have multiple valid outputs. One good summary might say, "Reset password; confirm email on file," while an equally valid one says, "Help me log in; verify my registered address." Scoring against only one reference penalizes perfectly good outputs. We recommend reference-based methods only when there's genuinely a single correct answer, like verifying whether a field was extracted correctly.

## Reference-free evaluation

Here, you check the output against criteria you define, without needing a gold answer. For the email summarizer, you might verify that the output includes a Sender: field, produces exactly three bullet points, and avoids quoted text from previous threads. You might also check that it doesn't invent details that aren't explicitly mentioned in the email. Correctness is usually a set of criteria like this (format, completeness, factuality) rather than matching a single right answer. You can automate these checks with rules or use another model as a judge. Most teams don't start with labeled datasets for their specific application, so reference-free evaluation is one practical option. This book focuses primarily on reference-free methods for that reason. That said, investing in reference data pays off significantly when you can do it. Even a small set of human-labeled

<!-- PDF_PAGE: 64 -->

# PDF p. 64

"golden" outputs (e.g., 50 to 100 examples) gives you a ground truth to validate automated judges against, catch regressions on known-good cases, and measure improvement over time. The error analysis process in Chapter 3 naturally produces these labeled examples as a byproduct of reading and annotating traces. 2

## Comparative Evaluation

Once you have something working reasonably well, you might want to compare alternatives, such as different prompts, models, or retrieval methods. Now the question isn't "is this correct enough?" but "which of these is better?" Comparative evaluation typically takes one of these forms:

## Pairwise comparison

For each input, you generate two outputs, one from prompt A and one from prompt B. An evaluator (human or model) picks which one better meets some criterion. For the email summarizer, the question might be: "Which output more accurately captures the sender's requests without adding extra details?"

## Ranking and leaderboards

Instead of comparing just two outputs, evaluators rank three or more options for the same input. Aggregate these rankings across many inputs and you get systemlevel scores displayed as a leaderboard. Public benchmarks like LMArena use this format to compare different AI models. Some companies maintain internal leaderboards to track which prompt, model, or configuration performs best.

<!-- PDF_PAGE: 65 -->

# PDF p. 65

We do not cover comparative evaluation in depth in this book, because most teams' first bottleneck is getting a single configuration to work reliably. Comparative evaluation becomes useful once you have a working system and want to choose between alternatives (e.g., two prompts, two models, or two retrieval strategies). At that point, pairwise comparison is a low-cost way to make early development decisions quickly. For production changes with measurable user impact, statistically rigorous A/B testing is more appropriate. Chapter 9 touches on how comparative evaluation fits into the CI/CD workflow.

## Putting It Together

You now have the building blocks for an LLM agent. These include single LLM calls, conversations, retrieval, tools, and agent loops. You understand the two main evaluation approaches: absolute evaluation (is this good enough?) and comparative evaluation (which is better?). You've seen how to structure prompts with templates. When you run your prototype on real data, you'll find problems. The model might interpret instructions differently across inputs. Retrieval might return irrelevant documents. Output quality might vary unpredictably. These problems are your starting point for evaluation. The next chapter shows you how to analyze these problems systematically. You'll learn how to collect representative examples, categorize different types of failures, and distinguish between two root causes: specification failures (where your prompt was unclear or incomplete) and generalization failures (where the model behaves inconsistently despite clear instructions). This systematic error analysis is the foundation for everything that follows in the book.

<!-- PDF_PAGE: 66 -->

# PDF p. 66

error analysis is the foundation for everything that follows in
the book.


  1 The code examples in this book pin a specific model version (e.g., gpt-4o-
   2024-08-06). By the time you read this, newer versions will be available.
   Replace the model string with whatever version is current for your provider;
   the API patterns stay the same. Chapter 9 discusses why pinning model
   versions matters for reproducibility.
  2 As more agents perform long-running, multi-step workloads (e.g., tool
   chains, RAG pipelines, multi-session workflows), reference-based evaluation
   becomes increasingly important because LLM judges and other reference-
   free methods struggle with complex, multi-step outputs, and labeled
   ground truth is more deterministic and reliable. As your product matures, it
   may be worth spending the time to curate labeled evaluation datasets for
   these systems. We do not cover reference-based evaluation in depth here,
   but Chen et al. (2021), Jain et al. (2025), and Yang et al. (2025) are good
   starting points for how benchmarks with labeled ground truth are
   constructed.

                           OceanofPDF.com
