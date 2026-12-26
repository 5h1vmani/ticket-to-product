# Level 3: Check

You receive work that looks finished. Some of it is wrong. You learn to find out which part.

**What the AI may do:** It may answer questions about how to check something. It may not tell
you what is wrong until you have given your own list.

**Communication skill:** Write a review comment that a colleague can act on. Say what is wrong,
what effect it has, and how you know.

## Ticket 3.1: Test a report

Read [the report](../exercises/doubt/report.md). An AI wrote it from
[this data](../exercises/data/loans.csv), and it sounds sure of itself.

Acceptance criteria:

- You put each numbered claim into one of three groups. They are correct, wrong, and not
  supported by the data.
- For each claim, you show the calculation or say what evidence is missing.
- You rewrite the report in at most 100 words, with only what you can prove.

Questions:

1. Which claim had correct numbers but a wrong conclusion?
2. When is the average a bad description of a typical case?
3. Which sentence did you believe at first, and why?

## Ticket 3.2: Review code that passes its tests

Read [the rules](../exercises/review/SPEC.md). Then review `late_fee.py` and its tests in the
same folder. All the tests pass. The code does not follow the rules.

Run the tests with this command:

```bash
cd exercises/review && uv run --project ../../app/api pytest -q
```

Acceptance criteria:

- You write one review comment for each problem before you change any code.
- For each problem, you write a test that fails because of it.
- You fix the code, and all the correct tests pass.
- You correct any test that checks for the wrong result.

Questions:

1. How can all the tests pass when the code is wrong?
2. In what order did you read the rules, the code, and the tests? Would you change that order?
3. Which problem would a user notice last?

## Ticket 3.3: Find a hidden bug

Commit your work. Ask the teacher to create a branch and put one realistic bug in your app. The
teacher tells you only what a user would report.

Acceptance criteria:

- You write your first guess before you open any code.
- You can make the bug happen every time, and you write the steps.
- You find the cause, and not only the place where the error appears.
- A new test fails with the bug and passes with your fix.
- You look for the same mistake in other places.

Questions:

1. What was your first guess, and what proved it right or wrong?
2. What is the difference between the cause and the symptom here?
3. Why did the existing tests not catch it?

## Show

Record three minutes. Explain one mistake that looked correct, and how you proved it was wrong.
