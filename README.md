# Ticket to product

This is a course for a new developer who works with AI coding agents. You begin by building
features from exact tickets. You end by deciding what to build, and defending that decision.

An AI agent of your choice is the teacher. The files in this repo tell it how to teach.
There are no marks and no scores.

## The seven levels

| Level | You receive | You learn to |
|---|---|---|
| [1. Follow](levels/1-follow.md) | An exact ticket for a small change | Read code and change it by hand |
| [2. Build](levels/2-build.md) | A full feature with clear criteria | Build across the frontend, API, and database |
| [3. Check](levels/3-check.md) | Work that looks finished | Find what is wrong with it |
| [4. Clarify](levels/4-clarify.md) | A vague request | Ask good questions before you build |
| [5. Measure](levels/5-measure.md) | Data and a question | Answer with evidence |
| [6. Direct](levels/6-direct.md) | A feature that agents will build | Write briefs, review work, and reject it |
| [7. Decide](levels/7-decide.md) | Eight requests and time for two | Choose, explain, and say no |

You build one practice app through the whole course. It is a desk that lends items to people.

## Set up

You need Git, Python 3.12 or newer, [uv](https://docs.astral.sh/uv/), and Node. Use Node 24.15 or
a newer 24 release. Node 22.22.2 or a newer 22 release also works.

1. Make your own copy of this repo. Keep it private, because your notes will be in it.
2. Start the API in one terminal:

   ```bash
   cd app/api && uv sync && uv run uvicorn lending.main:app --reload
   ```

3. Start the web app in a second terminal, and open the address it prints:

   ```bash
   cd app/web && npm install && npm run dev
   ```

4. Open your AI agent in the root folder of the repo, and send this message:

   > Read AGENTS.md. You are my teacher. Start my next ticket.

## How each ticket works

1. Read the ticket. Tell the teacher in your own words what it asks for.
2. Copy `progress/TEMPLATE.md` to `progress/1-1.md` for ticket 1.1. Write your plan there.
3. Build it on a branch. Each level says what the AI may do for you.
4. Run the tests. Ask the teacher to review your work.
5. Answer the teacher's questions with every other AI tool and file closed.
6. Finish your note, commit it, and merge the branch.

To see where you are, run `python3 scripts/check.py`.

## How each level ends

You record yourself for three minutes. You show what you built and explain one decision.
You use no script and no AI. Your mentor watches it and asks you two questions.
[MENTOR.md](MENTOR.md) explains the mentor's part.

## The honesty rule

You write your notes and answers yourself. Rough English is fine, and "I don't know" is a good
answer. The teacher cannot see whether another AI answered for you. If one did, you finish the
ticket and learn nothing from it. Do that ticket again.
