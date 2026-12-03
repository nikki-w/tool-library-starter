# Task 1:

Then deliberately try three things before you guard against them, and write down in day-4-notes.md exactly what happened:

1. Send an empty question, and one that's only spaces.

 - An empty user bubble was added to the chat.


2. Send a second question while the first is still loading. What appears, and in which order?

    - Both questions were added instantly and the first resolved question from the LLm came through first


3. Make the server return an error. Stop the server, or temporarily send {} instead of {"question": ...}. What does the UI show?

    - No message appeared


