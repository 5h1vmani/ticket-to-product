# Level 6: Direct

Agents write the code. You are responsible for the result.

**What the AI may do:** Agents in new sessions may build anything that you brief them to build.
You do not fix their code by hand. You improve the brief, or you send the work back. The
teacher does not improve your brief before you use it.

**Communication skill:** Write a brief that a stranger could follow.

## Ticket 6.1: Brief one agent

The feature is a history page. It shows every past loan of one item, with the newest first.

Acceptance criteria:

- Your brief is at most 250 words. It holds the goal, the limits, the criteria, and the checks.
- An agent in a new session builds from the brief alone. You do not add anything in the chat.
- You compare the result with each criterion before you read the agent's own summary.
- You change the brief and run it again in a new session. You write what improved.

Questions:

1. What did the agent guess, because your brief did not say it?
2. What did the agent claim that was not true?
3. Which sentence in the brief had the most effect?

## Ticket 6.2: Direct two agents at once

The feature is reservations. A person can reserve an item that is on loan. When it comes back,
the page shows who is next.

Acceptance criteria:

- You split the work into two parts, and you write the API contract between them first.
- The two agents never change the same file.
- Each agent works on its own branch or in its own worktree.
- You merge both parts, and the full feature works with tests.

Questions:

1. How did you decide where to split the work?
2. What went wrong when you joined the parts?
3. Was this faster than one agent? Include your own time.

## Ticket 6.3: Judge a review

Ask an agent in a new session to review your reservations feature.

Acceptance criteria:

- You mark each finding as correct, wrong, or not worth fixing, with a reason.
- You prove each correct finding with a failing test or clear steps.
- You name one problem that the reviewer missed.
- You send the correct findings to an agent, and you check the fixes.

Questions:

1. Which finding sounded serious but was not?
2. How do you decide that something is not worth fixing?
3. Which checks can a script do instead of a reviewer?

## Show

Record three minutes. Explain one piece of agent work that you rejected, and why.
