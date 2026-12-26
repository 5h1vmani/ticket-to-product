# Ticket to product

This is a self-study course for people who want to build software with AI agents, and do it well.
Agents write the code. You learn to do the rest: decide, direct, check, and explain.

You begin with one exact ticket and one prompt. You end by deciding what a product needs.

## What you will learn

| Level | Skill | You will be able to |
|---|---|---|
| [0. Start](levels/0-start.md) | Your starting point | Compare your work now with your work at the end |
| [1. Prompt](levels/1-prompt.md) | Prompt engineering | Give an agent what it needs to do one task well |
| [2. Scope](levels/2-scope.md) | Specification | Turn a short request into an agreed scope |
| [3. Design](levels/3-design.md) | Architecture | Read a proposed design and correct it |
| [4. Verify](levels/4-verify.md) | Review, testing, debugging, security | Prove what is right and find what is wrong |
| [5. Harness](levels/5-harness.md) | Harness engineering | Improve the rules and checks around an agent |
| [6. Direct](levels/6-direct.md) | Working with several agents | Split, delegate, compare, and control cost |
| [7. AI features](levels/7-ai-features.md) | Building with a model | Build a feature that calls a model, and test it |
| [8. Decide](levels/8-decide.md) | Product judgment | Use evidence to choose, refuse, and explain |

You build one practice app through the whole course. It is a desk that lends items to people.

## The honesty rule

There are no marks and no scores. The answers are in the `teacher/` folder, and nothing stops you
from opening them. If you cheat, you lose the lesson. If you work through it, you learn.

Rough English is fine. "I don't know" is a good answer, because the teacher can help with it.

## Set up

You need Git, Python 3.12 or newer, [uv](https://docs.astral.sh/uv/), and Node. Use Node 24.15 or
a newer 24 release. Node 22.22.2 or a newer 22 release also works.

You also need an AI coding agent that can read files and run commands. Any provider is fine.

1. Make your own copy of this repo. Keep it private, because your notes will be in it.
2. Start the API in one terminal:

   ```bash
   cd app/api && uv sync && uv run uvicorn lending.main:app --reload
   ```

3. Start the web app in a second terminal, and open the address it prints:

   ```bash
   cd app/web && npm install && npm run dev
   ```

## Two sessions, two jobs

You work with two separate AI sessions. Do not mix them.

**The teacher** asks you questions and reviews your work. Open your agent in the root folder and
send this message:

> Read teacher/TEACHER.md. You are my teacher. Start my next step.

**The builder** writes the code. Open a new session in the `app/` folder. You decide what to tell
it, and that is the skill you practise. Start a new builder session for each ticket.

You can use a different provider for each one.

## How each ticket works

1. **Scope.** Settle what is wanted. Write it in your note before anything is built.
2. **Design.** Ask the builder for its plan. Read it, and correct its assumptions.
3. **Build.** Let the builder work on a branch.
4. **Verify.** Check each acceptance criterion yourself. Do not trust the builder's summary.
5. **Explain.** Answer the teacher's questions with other tools closed.
6. **Improve.** Decide whether a new rule or check would prevent a mistake you saw.

Then finish your note, commit, and merge the branch. [progress/README.md](progress/README.md)
explains the notes. To see where you are, run `python3 scripts/check.py`.

Levels 1 to 8 each end with a three-minute recording. You explain your work with no script and no
AI. If you have a mentor, give them [MENTOR.md](MENTOR.md).

## When you are stuck

1. Write what you expected and what happened.
2. Ask the teacher for a hint, and not for the answer.
3. After 30 minutes with no progress, start a new builder session with a better prompt.
4. If you still cannot continue, write what you do not know in your note, and ask a person.
