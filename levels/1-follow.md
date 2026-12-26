# Level 1: Follow

You receive exact tickets. You learn to read code, change it by hand, and say what changed.

**What the AI may do:** It may explain, give hints, and review. It may not write code for you.
You type every line yourself.

**Communication skill:** Explain a change in five sentences to someone who has not seen it.

## Ticket 1.1: Show how many items there are

First, follow one request through the app. Add an item in the browser. Then find each place in
the code that the item's name passes through, from the button to the database and back.

Then change the heading "Items" so that it shows the number of items.

Acceptance criteria:

- With three items, the heading reads "Items (3)".
- With no items, the heading reads "Items (0)".
- While the items load, the heading reads "Items", with no number.
- A test covers the heading with items in the list.

Questions:

1. Which files does the item's name pass through, in order?
2. What does the browser send, and what does the API send back?
3. Why does the heading show no number while the items load?

## Ticket 1.2: Store a note with an item

Change only the API and the database. An item can have a note, such as "The charger is missing".

Acceptance criteria:

- `POST /api/items` accepts an optional `note` of at most 200 characters.
- A longer note is refused with status 422, and nothing is saved.
- `GET /api/items` returns the note of each item. It is `null` when there is no note.
- Tests cover an item with a note, without a note, and with a note that is too long.
- The app still starts with the database file you already have.

Questions:

1. Why did the app fail with your old database file, and how did you solve it?
2. Why must the API check the length, even if the web form also checks it?
3. What does each of the status codes 201, 422, and 500 tell the caller?

## Ticket 1.3: Show the note on the page

Acceptance criteria:

- The form has a field with the label "Note (optional)".
- An item with a note shows the note under its name.
- An item with no note shows no empty space or label.
- After an item is added, both fields are empty.
- Tests cover an item with a note and an item without one.

Questions:

1. What is state in React, and which state did you add?
2. What happens on the screen between the click and the new item appearing?
3. If the API returned an error now, what would the person see?

## Show

Record three minutes. Add an item with a note, and explain the path it takes through the code.
