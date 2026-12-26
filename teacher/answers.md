# Answers for the teacher

If you are the learner, stop here. Reading this file removes the lesson.

## Ticket 3.1

| Claim | Group | Reason |
|---|---|---|
| 1 | Correct count | There are 240 rows. "Strong demand" has no comparison, so it is not supported. |
| 2 | Correct | 59 of 240 is 24.6%. This counts 3 items that were still out and overdue. |
| 3 | Correct | 22 of 45 camera loans were late. |
| 4 | Wrong | 14 of 65 cable loans were late, which is 21.5%. The reason given is also not supported. |
| 5 | Wrong conclusion | Design has the most late loans because it borrows most. Its rate is 22 of 95, or 23.2%, the lowest of the four teams. |
| 6 | Misleading | The mean of the 56 late returns is 5.55 days. The median is 3 days. A few very late items raise the mean. |
| 7 | Correct | 9 rows have no return date, and 3 of them were due before 31 March. |
| 8 | Not supported | The two rates are correct. The data gives no cause. Also, 6 March loans were still out and not yet due, so the March rate may rise. |
| 9 | Not supported | The data holds nothing about reminders. |

Late rates by team are Design 23.2%, Support 23.8%, Sales 26.0%, and Finance 26.9%. Finance has
only 26 loans, so its rate is uncertain. The differences between teams are small.

## Ticket 3.2

1. The `+ 1` charges one day too many. A return on the due date costs 5 and must cost 0.
2. The maximum applies to the person's total. It must apply to each loan, inside `loan_fee`.
3. `today: date = date.today()` runs once, when Python loads the file. A server that runs for
   days uses an old date. The fix is a required argument, or `None` as the default.
4. `test_a_late_return_has_a_fee` expects 20 for three late days. The correct fee is 15.

The third problem is the one a user would notice last. The test with `> 0` is also weak,
because it accepts almost any fee.

## Ticket 3.3

Commit nothing on the learner's own branch. Create a new branch from their latest commit, and
put one bug in it. Use a neutral commit message. Good choices are:

- `<=` in place of `<` in the overdue rule.
- An old list on the page after an item is returned.
- A return that updates the wrong loan when an item has several loans.

Make sure that the existing tests still pass. Tell the learner only what a user would see. They
could read the code difference in Git, so ask them not to do that until they have a cause.

## Ticket 5.1

| Category | Late | Loans | Rate |
|---|---|---|---|
| Camera | 22 | 45 | 48.9% |
| Cable | 14 | 65 | 21.5% |
| Laptop | 13 | 70 | 18.6% |
| Projector | 10 | 60 | 16.7% |

A late item is usually 3 days late, by the median. No team stands out clearly, as the team rates
for ticket 3.1 show. "Trouble" can also mean days late, so accept another clear definition.

## Ticket 5.3

There is no single correct answer. A strong page is about cameras, because the evidence there is
clearest. A weak page promises a result that the data cannot show.
