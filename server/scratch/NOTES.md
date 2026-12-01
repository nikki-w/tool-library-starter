# Task 1:

1. One sentence naming a specific difference between reply 1 and reply 2 (tone, scope, what it assumed "you" meant, and so on). "It was different" is not enough.

- Reply 1 thought that it's job was to list tools suitable to do the job the user was asking, listing its use, pros and cons but reply 2 assumed there was a finite list of tools available to borrow to do the job.


2. For reply 3: did the honesty instruction actually stop the model inventing a list of tools? Quote the part of the reply that shows it.

- Yes, "I don't have access to the inventory information at this time, so I can't see what tile-cutting tools are currently available."


3. One sentence answering: does any of these system prompts give the model real knowledge of the Tool Library's stock? How do you know?

- No as there has been no data given to the LLM in any of the messages sent for it to have knowledge of any stock.


# Task 2:

1. Record the initial results in a table in NOTES.md.

```
Hi, could I borrow the extendable ladder this weekend? I want to clean the gutters.
  run 1: borrow_request
  run 2: borrow_request
  run 3: borrow_request
  run 4: borrow_request
  run 5: borrow_request
  run 6: borrow_request
  run 7: borrow_request
  run 8: borrow_request
  run 9: borrow_request
  run 10: borrow_request

  Bringing the hedge trimmer back early. Could I swap it for the leaf blower?
  run 1: borrow_request
  run 2: return_notice
  run 3: return_notice
  run 4: return_notice
  run 5: return_notice
  run 6: borrow_request
  run 7: borrow_request
  run 8: return_notice
  run 9: return_notice
  run 10: borrow_request

  Newsletter name:
  run 1: The Lending Hand
  run 2: The Borrower's Bulletin
  run 3: The Loan Ranger
  ```

2. Change only temperature and top_p, in both functions, until both messages give the same category on all ten runs. Record the new table, and note how the newsletter names changed.

- The newsletter names are all universal.

  ```
Hi, could I borrow the extendable ladder this weekend? I want to clean the gutters.
  run 1: borrow_request
  run 2: borrow_request
  run 3: borrow_request
  run 4: borrow_request
  run 5: borrow_request
  run 6: borrow_request
  run 7: borrow_request
  run 8: borrow_request
  run 9: borrow_request
  run 10: borrow_request

Bringing the hedge trimmer back early. Could I swap it for the leaf blower?
  run 1: return_notice
  run 2: return_notice
  run 3: return_notice
  run 4: return_notice
  run 5: return_notice
  run 6: return_notice
  run 7: return_notice
  run 8: return_notice
  run 9: return_notice
  run 10: return_notice

Newsletter name:
  run 1: The Lending Edge
  run 2: The Lending Edge
  run 3: The Lending Edge
    ```

3. Write two or three sentences explaining why your settings work, in terms of what happens to the probabilities of the next token. "I lowered the temperature" restates the change but it doesn't explain it.

- Lower temperature and top-p means higher probability tokens have higher weighting and there's less options for the LLm to choose from, making responses more consistent


4. Look at the second message. It's ambiguous. Is the category your settings now consistently produce the right one? Write one sentence on the difference between "consistent" and "correct".

- Consistent means it'll give the same (or very similar) answer, "correctness" can't be measured for this as there is no ideal answer as one hasn't been specified.