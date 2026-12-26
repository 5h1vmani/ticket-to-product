# Level 2: Build

You receive full features with clear criteria. You plan the work, and then you build it.

**What the AI may do:** It may write code after you have written your plan. You choose the
approach. You must be able to explain every line that you keep.

**Communication skill:** Give a status update in three sentences. Say what is done, what is
next, and what stops you. The teacher asks for one in the middle of each ticket.

## Ticket 2.1: Lend an item

Staff need to record who has an item and when it is due back.

Acceptance criteria:

- `POST /api/items/{id}/loans` accepts `borrower` and `due_on`, and answers with status 201.
- A blank borrower, or a due date before today, is refused with status 422.
- An item that does not exist gives status 404.
- An item that is already on loan gives status 409.
- The page shows the borrower and the due date of each item on loan.
- An item that is not on loan has a "Lend" action.
- Tests cover each status code.

Questions:

1. Why is a loan a separate table, and not two more columns on the item?
2. What happens if two people lend the same item in the same second?
3. Which line did the AI write that you had to ask about? What does it do?

## Ticket 2.2: Return an item

Acceptance criteria:

- `POST /api/loans/{id}/return` records the date of return.
- A second return of the same loan gives status 409, and the first date does not change.
- The item can be lent again after it is returned.
- The old loan stays in the database.
- The page has a "Return" action, and it cannot be sent twice by a double click.
- Tests cover a return, a second return, and a new loan after a return.

Questions:

1. Why do we keep the old loan?
2. How does your code know that an item is on loan now?
3. The button is disabled after a click. Why does the API still need its own check?

## Ticket 2.3: Find overdue items

An item is overdue when its due date is before today and it has not been returned.

Acceptance criteria:

- `GET /api/items?status=overdue` returns only overdue items.
- An item that is due today is not overdue.
- An unknown status gives status 422.
- The page has a filter with "All" and "Overdue".
- The page says so clearly when no item is overdue.
- Tests cover an item due yesterday, today, and tomorrow.

Questions:

1. How do your tests stay correct tomorrow?
2. Whose "today" does your code use, the browser's or the server's? When does that matter?
3. Why is the filter in the API, and not only on the page?

## Show

Record three minutes. Lend an item, return it, and explain one rule that the API protects.
