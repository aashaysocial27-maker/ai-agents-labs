# The 43 AI Agents concepts and the earlier concepts they build on

Generated from `agentlab/concepts.py`.

## By step

| # | Concept | Lab | Chain | In one line |
|---|---|---|---|---|
| 7 | Intent classification | 1 · Understand | Focus | Work out what the user wants before deciding how to handle it. |
| 29 | Skip the LLM when you can | 1 · Understand | Focus | If plain code can answer reliably, don't call a model at all. |
| 1 | Tool calling | 2 · Use tools | Action | The model asks your code to run a function, and reads the result. |
| 3 | Tool design | 2 · Use tools | Action | Tools with clear names, narrow inputs and helpful errors. |
| 30 | Tool call validation | 2 · Use tools | Action | Check every tool call before it runs. |
| 8 | Fallback for bad model output | 2 · Use tools | Action | What to do when the model's answer is broken, empty or unsafe. |
| 2 | Tool execution workflows | 2 · Use tools | Action | Run several tool calls in the right order, safely. |
| 9 | Web search tool | 3 · Connect | Reach | Let the agent look things up on the public internet. |
| 10 | External API integration | 3 · Connect | Reach | Connect the agent to other companies' services through their APIs. |
| 31 | MCP vs API vs tool call | 3 · Connect | Reach | Three different things that are often confused. |
| 11 | MCP servers | 3 · Connect | Reach | A service that offers tools and data to AI apps in a standard way. |
| 12 | MCP clients | 3 · Connect | Reach | The part of an AI app that connects to MCP servers. |
| 32 | Agent skills | 3 · Connect | Reach | Packaged know-how an agent loads only when a task needs it. |
| 4 | The agent loop | 4 · Loop & plan | Reasoning | Think, act, observe, and repeat until the task is done. |
| 5 | ReAct pattern | 4 · Loop & plan | Reasoning | Reason out loud, then act, then look at the result. |
| 23 | Planning | 4 · Loop & plan | Reasoning | Decide the steps before starting, then follow and adjust. |
| 28 | Parallel steps | 4 · Loop & plan | Reasoning | Run independent steps at the same time. |
| 24 | Reflection | 4 · Loop & plan | Reasoning | Check your own work before showing it. |
| 6 | Stop conditions | 4 · Loop & plan | Reasoning | Know when to finish, and when to give up or ask for help. |
| 16 | Context engineering | 5 · Context | Focus | Decide exactly what the model sees at each step. |
| 18 | Short-term memory | 5 · Context | Focus | What the agent remembers within this conversation or task. |
| 17 | Context compaction | 5 · Context | Focus | Shrink the conversation so far without losing what matters. |
| 19 | Long-term memory | 6 · Recall | Recall | What the agent remembers about a user across conversations. |
| 41 | Memory cold start | 6 · Recall | Recall | What the agent does when it knows nothing about the user yet. |
| 22 | Memory retrieval | 6 · Recall | Recall | Find the few memories that matter for this task. |
| 39 | Time-aware memory | 6 · Recall | Recall | Memories know when they were true, and when they stop being true. |
| 40 | Conversation history search | 6 · Recall | Recall | Search the full record of past conversations when memories aren't enough. |
| 38 | Explicit memory ("remember this") | 7 · Remember | Remember | When the user says "remember this", save it straight away. |
| 20 | Memory extraction | 7 · Remember | Remember | Pull useful, lasting facts out of a conversation automatically. |
| 42 | Validate memory before saving | 7 · Remember | Remember | Check every memory before it is stored. |
| 21 | Memory updates and conflicts | 7 · Remember | Remember | When a new memory disagrees with an old one. |
| 37 | Async memory writes | 7 · Remember | Remember | Save memories in the background so the user never waits. |
| 36 | Memory consolidation | 7 · Remember | Remember | Tidy memory over time: merge, summarise and forget. |
| 25 | Research / writer split | 8 · Team up | Teamwork | One agent gathers the facts, another writes the answer. |
| 26 | Orchestrator-worker pattern | 8 · Team up | Teamwork | A lead agent splits the work and hands parts to worker agents. |
| 27 | Multi-agent handoffs | 8 · Team up | Teamwork | One agent passes the conversation to a more suitable agent. |
| 34 | A2A protocol | 8 · Team up | Teamwork | A standard way for agents from different organisations to work together. |
| 35 | Harness engineering | 9 · Production | Production | Everything you build around the model to make it a reliable agent. |
| 13 | LangGraph | 9 · Production | Production | Build an agent as a graph of steps with shared state. |
| 33 | OpenAI Agents SDK | 9 · Production | Production | A lightweight way to build agents from agents, tools and handoffs. |
| 14 | State and checkpoints | 9 · Production | Production | Save the agent's progress after every step. |
| 15 | Human in the loop | 9 · Production | Production | Pause and ask a person before important or uncertain actions. |
| 43 | Checkpoint pruning | 9 · Production | Production | Keep the checkpoints you need, delete the rest. |

## Chains

- **Focus** (7 → 29 → 16 → 18 → 17): Use the model only when needed, and give it exactly what it needs.
- **Action** (3 → 1 → 30 → 8 → 2): How an agent safely does things in the real world.
- **Reach** (9 → 10 → 31 → 11 → 12 → 32): How an agent connects to information and systems outside itself.
- **Reasoning** (4 → 5 → 23 → 28 → 24 → 6): How an agent thinks, acts and knows when it is done.
- **Recall** (19 → 41 → 22 → 39 → 40): What the agent remembers about the user, and how it finds it.
- **Remember** (38 → 20 → 42 → 21 → 37 → 36): How new memories are written, checked and kept tidy.
- **Teamwork** (25 → 26 → 27 → 34): When one agent is not enough.
- **Production** (35 → 13 → 33 → 14 → 15 → 43): Running agents reliably for real customers.

## Bridge from the LLM, RAG and System Design tracks

| Agents concept | Builds on | How |
|---|---|---|
| 1 · Tool calling | [LLM 9 · Structured outputs](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/05_model_writes.ipynb) (LLM Lab 5) | a tool call is a structured output that your code runs |
| 2 · Tool execution workflows | [SD 8 · Timeouts](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/06_survive_failure.ipynb) (SD Lab 6) | every tool call has a timeout, so a slow service can't stall the task |
| 2 · Tool execution workflows | [SD 10 · Async job pipelines](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/07_scale_and_spend.ipynb) (SD Lab 7) | side effects such as the SMS go through a queue with idempotency keys |
| 3 · Tool design | [LLM 6 · Prompt engineering](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/02_build_the_prompt.ipynb) (LLM Lab 2) | a tool's name and description are a prompt the model reads on every turn |
| 4 · The agent loop | [LLM 12 · Token pricing](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/03_count_and_price.ipynb) (LLM Lab 3) | every turn re-sends the conversation, so input tokens and cost grow each turn |
| 4 · The agent loop | [LLM 10 · Prompt caching](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/04_model_reads_it.ipynb) (LLM Lab 4) | the repeated start of each turn is cached, which keeps the loop affordable |
| 5 · ReAct pattern | [LLM 18 · Chain of thought](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/02_build_the_prompt.ipynb) (LLM Lab 2) | the thought before each action is chain of thought, one sentence at a time |
| 6 · Stop conditions | [SD 5 · Token budgets](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/03_budget_and_cache.ipynb) (SD Lab 3) | a token budget per task is one of the stop conditions |
| 6 · Stop conditions | [SD 8 · Timeouts](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/06_survive_failure.ipynb) (SD Lab 6) | so is a time limit |
| 7 · Intent classification | [SD 2 · Model routing](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/02_gateway_and_route.ipynb) (SD Lab 2) | intent classification is model routing moved one step earlier: decide the path before any model runs |
| 7 · Intent classification | [RAG 4 · Embeddings](https://colab.research.google.com/github/aashaysocial27-maker/rag-concepts-labs/blob/main/notebooks/03_embed_and_index.ipynb) (RAG Lab 3) | the classifier reads the message as an embedding |
| 8 · Fallback for bad model output | [LLM 9 · Structured outputs](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/05_model_writes.ipynb) (LLM Lab 5) | the first rung of the ladder is asking again for output that matches the schema |
| 8 · Fallback for bad model output | [SD 15 · Model fallbacks](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/06_survive_failure.ipynb) (SD Lab 6) | the last rungs are a stronger model, then a fixed template: a fallback chain |
| 9 · Web search tool | [LLM 15 · Grounding with IDs](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/06_check_the_answer.ipynb) (LLM Lab 6) | search results come back with IDs, so the answer can cite them |
| 9 · Web search tool | [RAG 13 · Citations](https://colab.research.google.com/github/aashaysocial27-maker/rag-concepts-labs/blob/main/notebooks/06_answer_and_cite.ipynb) (RAG Lab 6) | a web result is cited like a policy chunk |
| 10 · External API integration | [SD 7 · Provider rate limits](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/06_survive_failure.ipynb) (SD Lab 6) | a partner's API has rate limits, like a model provider's |
| 10 · External API integration | [SD 9 · Circuit breakers](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/06_survive_failure.ipynb) (SD Lab 6) | a circuit breaker stops calls to a partner that keeps failing |
| 11 · MCP servers | [SD 16 · LLM gateways (LiteLLM)](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/02_gateway_and_route.ipynb) (SD Lab 2) | an MCP server is a gateway for tools: one front door, many apps |
| 12 · MCP clients | new in this track | |
| 13 · LangGraph | new in this track | |
| 14 · State and checkpoints | [SD 10 · Async job pipelines](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/07_scale_and_spend.ipynb) (SD Lab 7) | a checkpointed run resumes like a retried job, without repeating side effects |
| 15 · Human in the loop | new in this track | |
| 16 · Context engineering | [LLM 4 · Context window](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/03_count_and_price.ipynb) (LLM Lab 3) | the window is the hard limit; context engineering decides what earns a place |
| 16 · Context engineering | [LLM 11 · Cache-friendly order](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/04_model_reads_it.ipynb) (LLM Lab 4) | stable parts first, so the prefix cache hits on every turn |
| 16 · Context engineering | [SD 6 · Context window management](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/03_budget_and_cache.ipynb) (SD Lab 3) | the same window management, now rebuilt before every step of the loop |
| 17 · Context compaction | [SD 6 · Context window management](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/03_budget_and_cache.ipynb) (SD Lab 3) | compaction is the history summary, done mid-task when the window fills |
| 18 · Short-term memory | [LLM 4 · Context window](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/03_count_and_price.ipynb) (LLM Lab 3) | short-term memory is what is kept in the window for this task |
| 19 · Long-term memory | [RAG 7 · pgvector](https://colab.research.google.com/github/aashaysocial27-maker/rag-concepts-labs/blob/main/notebooks/03_embed_and_index.ipynb) (RAG Lab 3) | memories live in Postgres with pgvector, like the policy chunks |
| 19 · Long-term memory | [RAG 8 · Metadata filtering](https://colab.research.google.com/github/aashaysocial27-maker/rag-concepts-labs/blob/main/notebooks/05_retrieve_and_rank.ipynb) (RAG Lab 5) | every search is filtered to one user, like a metadata filter |
| 20 · Memory extraction | [LLM 9 · Structured outputs](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/05_model_writes.ipynb) (LLM Lab 5) | a small model extracts facts as structured output, with a quote as evidence |
| 21 · Memory updates and conflicts | new in this track | |
| 22 · Memory retrieval | [RAG 5 · Cosine similarity](https://colab.research.google.com/github/aashaysocial27-maker/rag-concepts-labs/blob/main/notebooks/03_embed_and_index.ipynb) (RAG Lab 3) | relevance is cosine similarity between the task and each memory |
| 22 · Memory retrieval | [RAG 14 · Recall@k](https://colab.research.google.com/github/aashaysocial27-maker/rag-concepts-labs/blob/main/notebooks/07_measure.ipynb) (RAG Lab 7) | retrieval is measured the same way: is the needed memory in the top k? |
| 23 · Planning | [LLM 19 · Reasoning models](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/01_choose_the_model.ipynb) (LLM Lab 1) | a reasoning model writes the plan for long tasks |
| 24 · Reflection | [LLM 14 · Hallucinations](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/06_check_the_answer.ipynb) (LLM Lab 6) | reflection catches hallucinated facts before the customer sees them |
| 24 · Reflection | [LLM 15 · Grounding with IDs](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/06_check_the_answer.ipynb) (LLM Lab 6) | the review checks each claim against its source ID |
| 25 · Research / writer split | [LLM 16 · Model selection](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/01_choose_the_model.ipynb) (LLM Lab 1) | the writer can be a small model, because the researcher has done the hard part |
| 25 · Research / writer split | [RAG 13 · Citations](https://colab.research.google.com/github/aashaysocial27-maker/rag-concepts-labs/blob/main/notebooks/06_answer_and_cite.ipynb) (RAG Lab 6) | the fact sheet keeps the citations |
| 26 · Orchestrator-worker pattern | [RAG 12 · Agentic RAG](https://colab.research.google.com/github/aashaysocial27-maker/rag-concepts-labs/blob/main/notebooks/06_answer_and_cite.ipynb) (RAG Lab 6) | agentic RAG was one agent deciding what to search; here a lead agent splits the work |
| 27 · Multi-agent handoffs | [SD 2 · Model routing](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/02_gateway_and_route.ipynb) (SD Lab 2) | a handoff routes the conversation to the right agent, as routing picks the right model |
| 28 · Parallel steps | [SD 7 · Provider rate limits](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/06_survive_failure.ipynb) (SD Lab 6) | parallel calls reach a partner's rate limit sooner |
| 29 · Skip the LLM when you can | [SD 13 · Cost optimization](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/07_scale_and_spend.ipynb) (SD Lab 7) | the cheapest call is the one you don't make: code answers a third of messages for almost nothing |
| 30 · Tool call validation | [LLM 9 · Structured outputs](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/05_model_writes.ipynb) (LLM Lab 5) | the first check is the same JSON schema the model was asked to follow |
| 31 · MCP vs API vs tool call | new in this track | |
| 32 · Agent skills | [LLM 7 · System prompts](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/02_build_the_prompt.ipynb) (LLM Lab 2) | a skill is a block of instructions, like a system prompt, loaded only when needed |
| 33 · OpenAI Agents SDK | new in this track | |
| 34 · A2A protocol | [SD 8 · Timeouts](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/06_survive_failure.ipynb) (SD Lab 6) | every call to a partner's agent has a timeout and a fallback |
| 35 · Harness engineering | [LLM 16 · Model selection](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/01_choose_the_model.ipynb) (LLM Lab 1) | every change is tested on a fixed set of tasks before it ships, as models were chosen |
| 36 · Memory consolidation | [SD 27 · Batch inference](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/07_scale_and_spend.ipynb) (SD Lab 7) | consolidation runs as a nightly batch job |
| 37 · Async memory writes | [SD 10 · Async job pipelines](https://colab.research.google.com/github/aashaysocial27-maker/ai-system-design-labs/blob/main/notebooks/07_scale_and_spend.ipynb) (SD Lab 7) | memory writes are background jobs on a queue, sized with Little's law |
| 38 · Explicit memory ("remember this") | new in this track | |
| 39 · Time-aware memory | [RAG 8 · Metadata filtering](https://colab.research.google.com/github/aashaysocial27-maker/rag-concepts-labs/blob/main/notebooks/05_retrieve_and_rank.ipynb) (RAG Lab 5) | "still true today" is a filter on valid_from and valid_until, like a policy's status |
| 40 · Conversation history search | [RAG 10 · Hybrid search](https://colab.research.google.com/github/aashaysocial27-maker/rag-concepts-labs/blob/main/notebooks/05_retrieve_and_rank.ipynb) (RAG Lab 5) | history search is hybrid search with rank fusion over past conversations |
| 41 · Memory cold start | new in this track | |
| 42 · Validate memory before saving | [LLM 14 · Hallucinations](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/06_check_the_answer.ipynb) (LLM Lab 6) | an extracted fact can be invented, so it is checked against the conversation first |
| 43 · Checkpoint pruning | new in this track | |
