# Level 5: Measure

You receive data and a question. You learn to answer with evidence, and to say what you do not
know.

**What the AI may do:** It may write queries and code. You check every number in a second way
before you use it.

**Communication skill:** Write one page that begins with the answer.

## Ticket 5.1: Answer three questions

Use [the loan data](../exercises/data/loans.csv). It was taken on 31 March 2026. An empty
`returned_on` means that the item was still out on that day.

1. Which category is returned late most often?
2. When an item is late, how late is it usually?
3. Which team causes the most trouble with late returns?

Acceptance criteria:

- You write what you expect before you look at the data.
- Each answer has a number, the count behind it, and one limit of the data.
- You check each number in two different ways.
- Your code is saved, and another person can run it again.

Questions:

1. Which of your expectations was wrong?
2. Why does a count give a different answer from a rate?
3. How did you treat the items that were still out?

## Ticket 5.2: Add a numbers page

Add a page to your app that shows at most three numbers. You choose them.

Acceptance criteria:

- For each number, you name a decision that somebody could make with it.
- Each number is calculated in the API, and a test checks it against data you counted by hand.
- The page makes sense when there are no loans.
- The page says which period the numbers cover.

Questions:

1. Which number did you leave out, and why?
2. How could one of your numbers mislead somebody?
3. What would you do if one of the numbers doubled next week?

## Ticket 5.3: Recommend one action

The lending desk can change one thing next month. Use the data to recommend it.

Acceptance criteria:

- The page has at most 300 words, and the first sentence is the recommendation.
- It says what the data shows, what it does not show, and what you assume.
- It says what result would prove you wrong.
- The teacher plays a manager who disagrees. You answer three objections.

Questions:

1. What is your weakest argument?
2. Which objection was fair, and what did you change because of it?
3. What data would you collect next?

## Show

Record three minutes. Give your recommendation to a person who does not write code.
