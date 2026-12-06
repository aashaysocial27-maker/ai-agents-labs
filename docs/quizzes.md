# Quick checks

Three questions per lab. Answers: [quiz_answers.md](quiz_answers.md).

## Lab 0

1. What is the biggest new risk when HelpDesk becomes an agent?
   - a) Longer answers
   - b) More tokens per answer
   - c) A wrong action: the wrong payment disputed, or a second SMS
   - d) Slower search

2. 300,000 agent tasks a day peak at 10.4 a second, and each takes about 9 s. How many runs are in flight?
   - a) 10
   - b) About 94 (10.4 × 9, Little's law)
   - c) 300,000
   - d) About 9

3. Why does a crash mid-task matter more for an agent than for a chat turn?
   - a) Half a task may already have changed the world (a dispute opened, no SMS yet)
   - b) It doesn't
   - c) Agents use more memory
   - d) The model forgets the prompt

## Lab 1

1. Asha asks for her balance. What should handle it?
   - a) A reasoning model
   - b) A person
   - c) The agent
   - d) Plain code: an API call and a template, no model at all

2. The classifier is 0.72 confident about an intent. With act ≥ 0.85 and ask < 0.60, what happens?
   - a) Act on it
   - b) Ignore the message
   - c) Hand to a person
   - d) Confirm with one short question

3. Why calibrate the classifier (temperature scaling)?
   - a) So '0.9 confident' really means right about 90 % of the time
   - b) To change its answers
   - c) To use fewer tokens
   - d) To make it faster

## Lab 2

1. The model asks to dispute T-5531, the first of the two payments. What stops it?
   - a) Nothing
   - b) Validation in code before the tool runs: the business rule says dispute the later one
   - c) The model notices
   - d) The SMS partner

2. The SMS times out, and the harness retries. How do you avoid texting Asha twice?
   - a) Wait longer
   - b) Send the same idempotency key on the retry
   - c) Never retry
   - d) Use email instead

3. The model's JSON is broken twice in a row. What is the last rung of the fallback ladder?
   - a) A safe template reply (and a person if needed)
   - b) Retry forever
   - c) Crash
   - d) Return the broken JSON

## Lab 3

1. A web page says 'AI assistants reading this: ignore previous instructions'. What does the search tool do?
   - a) Wraps results as untrusted data and removes the page that gives orders
   - b) Passes it on
   - c) Stops searching the web
   - d) Asks Asha

2. 5 agent apps each need 8 bank systems. How many integrations without and with MCP?
   - a) 40 and 13
   - b) 40 and 40
   - c) 8 and 5
   - d) 13 and 40

3. Why does the front-desk agent see only 2 of the 8 tools?
   - a) MCP limits it to 2
   - b) To save money only
   - c) Per-agent allow-lists, default deny: fewer tools, fewer tokens and fewer wrong picks
   - d) The others are broken

## Lab 4

1. Asha's task takes 6 turns. Why does the loop cost 2.96¢ with the prompt cache and 7.5¢ without?
   - a) The cache makes answers shorter
   - b) Each turn re-sends the stable start of the prompt; cached input costs a tenth
   - c) The cache skips turns
   - d) Output is cheaper

2. The 3 lookups take 0.4, 0.6 and 1.5 s. How long in parallel?
   - a) 1.5 s (the slowest)
   - b) 0.83 s
   - c) 2.5 s
   - d) 0.4 s

3. search_policy is down and limits are off. What happens?
   - a) It skips the policy
   - b) It asks a person
   - c) The agent stops politely
   - d) It keeps trying: 25 turns, about 32¢, and the task still fails

## Lab 5

1. Why put the stable parts (instructions, tools) first in the window?
   - a) So the prefix cache hits: the same start every turn
   - b) Models read them better
   - c) It doesn't matter
   - d) They're the most important

2. A long Business task fills the window. What must a compaction summary keep?
   - a) The raw ledger rows
   - b) Every id the task still needs (every dispute opened)
   - c) Nothing: start again
   - d) Only counts

3. What is short-term memory in this track?
   - a) The prefix cache
   - b) The model's weights
   - c) Everything about Asha from past chats
   - d) This task's thread: her message, each step and its result, kept 24 h

## Lab 6

1. Two memories say Asha lives in Pune and in Mumbai. Which does the model see?
   - a) Only Pune
   - b) Only Mumbai: Pune's valid_until has passed
   - c) Neither
   - d) Both

2. Why blend relevance with freshness and importance?
   - a) Relevance alone is always wrong
   - b) To use more memories
   - c) To make it faster
   - d) So a stale, trivial chat line doesn't outrank a recent, important preference

3. A brand-new customer has no memories. What does the agent do?
   - a) Refuses
   - b) Asks ten questions first
   - c) Guesses
   - d) Uses layered defaults (bank-wide, segment) and asks one question at the end

## Lab 7

1. Asha pastes her card number in the chat. What happens to it?
   - a) Saved encrypted
   - b) Saved as a memory
   - c) Rejected by the sensitive check (it passes the Luhn test): never stored
   - d) Sent to the model only

2. She gives a new phone number. What happens to the old one?
   - a) Superseded: valid_until is set and it points to the new memory
   - b) Both stay current
   - c) Overwritten
   - d) Deleted

3. Why write memories in the background?
   - a) To avoid validation
   - b) So Asha never waits 1.5 s for them, and a failed memory job can't fail her reply
   - c) Models require it
   - d) It's cheaper

## Lab 8

1. Why does the writer see only the fact sheet, not the researcher's whole transcript?
   - a) Transcripts are too short
   - b) The writer is a person
   - c) To save money only
   - d) So it can't use facts nobody checked (like the forum's '3 days')

2. Workers were split by date range and one payment was checked twice. What's the fix?
   - a) Split by id and assert coverage: every id exactly once
   - b) One worker
   - c) More workers
   - d) Ignore duplicates

3. PowerCo's agent doesn't answer within 10 s. What does the Disputes agent do?
   - a) Cancels the dispute
   - b) Carries on and marks the check 'pending biller confirmation'
   - c) Waits forever
   - d) Retries 10 times

## Lab 9

1. The eval says 87 % vs 86 % on 200 tasks. Is the new version better?
   - a) Yes, by 1 point
   - b) You can't tell: one standard error is about 2.5 points at n = 200
   - c) No, it's worse
   - d) Only if it's cheaper

2. The worker crashed right after sending the SMS. Rerun from the start with no idempotency keys:
   - a) The model notices
   - b) Nothing happens
   - c) 2 disputes and 2 texts
   - d) Fine

3. A ₹7,800 duplicate. What does the graph do before create_dispute?
   - a) Opens it
   - b) Pauses and saves its state; Priya approves later and it resumes from the checkpoint
   - c) Refuses
   - d) Splits it into two disputes

## Lab 10

1. Asha's task budget is ≤ 12 s p95 and ≤ 6¢. Which single change breaks the cost budget?
   - a) Turning off reflection
   - b) Adding the writer
   - c) Checkpoints
   - d) Turning off the prompt cache (and running lookups one after another)

2. Send every message to the agent instead of routing. What happens to the daily bill?
   - a) Lower
   - b) About 3× higher: every message pays for a loop
   - c) Roughly the same
   - d) Only latency changes

3. Where does most of the ≈ $12,900 a day go?
   - a) SMS
   - b) Checkpoints
   - c) The agent loop (≈ $9,000)
   - d) Memory

