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


# Task 3

1. Record what happened: did the retry rescue any? Did any raise MalformedReplyError?

- Retry didn't save any
- Some did raise a MalformedReply Error


2. Look at the results for messages 2 and 8. Do you agree with the urgency and next_action? Write one sentence for each.

- Yes the urgency and action seem correct for the request

**Summary:**

{'category': 'membership_question', 'urgency': 'low', 'next_action': 'send_info_packet'} <- Do I need to renew my membership before I can borrow anything else?

- Seems correctly classified and correct next_action listed


{'category': 'damage_report', 'urgency': 'high', 'next_action': 'escalate_to_staff'} <- The pressure washer I borrowed is leaking petrol and smells like it might be a fire hazard. What should I do?

- Seems correctly classified and correct next_action listed


{'category': 'return_notice', 'urgency': 'low', 'next_action': 'schedule_pickup'} <- I'll be returning the circular saw tomorrow morning when the library opens.

- Seems correctly classified and next_action doesn't seem to be a schedule_pickup as the member is dropping the item off themselves


{'category': 'membership_question', 'urgency': 'low', 'next_action': 'send_info_packet'} <- Are you open on bank holidays?

- Seems correctly classified and correct next_action listed


{'category': 'damage_report', 'urgency': 'medium', 'next_action': 'escalate_to_staff'} <- I noticed the tile saw blade is cracked. I don't think I caused it, but wanted to flag it before returning.

- Could seem to be correctly classified (could potentially be high due to damage being a safety issue) and correct next_action listed


{'category': 'borrow_request', 'urgency': 'low', 'next_action': 'schedule_pickup'} <- Can I reserve the rototiller for next month? No rush, just planning ahead.

- Seems correctly classified and correct next_action listed


{'category': 'membership_question', 'urgency': 'low', 'next_action': 'send_info_packet'} <- How much does an annual membership cost, and is there a discount for students?

- Seems correctly classified and correct next_action listed


{'category': 'borrow_request', 'urgency': 'high', 'next_action': 'escalate_to_staff'} <- I need a ladder urgently. A tree branch fell on my roof and I need to inspect the damage today.

- Seems correctly classified and correct next_action listed


# Task 4


1. Before reading the code closely, copy the log into NOTES.md as a table

 ___________________________________________________________________________________
| turn   | len(messages) | estimated input tokens       | growth from last estimate |
|--------|---------------|------------------------------|---------------------------|
| turn 1 | messages: 2   | estimated input tokens: 930  | NA                        |
|--------|---------------|------------------------------|---------------------------|
| turn 2 | messages: 5   | estimated input tokens: 1842 | 912                       |
|--------|---------------|------------------------------|---------------------------|
| turn 3 | messages: 8   | estimated input tokens: 2758 | 916                       |
|--------|---------------|------------------------------|---------------------------|
| turn 4 | messages: 11  | estimated input tokens: 3672 | 914                       |
|--------|---------------|------------------------------|---------------------------|
| turn 5 | messages: 14  | estimated input tokens: 4580 | 908                       |
|--------|---------------|------------------------------|---------------------------|

Stopped: Context budget exceeded: about 4580 tokens (budget 4000)


2. In two or three sentences, write your diagnosis: what is growing, by how much per turn, and which line of code causes it. Point at your numbers.

Input tokens grow by roughly 910 per turn and the line causing it is the `catalogue_message` in build_message as it sends the whole of `CATALOGUE_JSON` each time a request is made.


3. New output after fix:


| turn   | len(messages) | estimated input tokens       | growth from last estimate |
|--------|---------------|------------------------------|---------------------------|
| turn 1 | messages: 1   | estimated input tokens: 950  | NA                        |
|--------|---------------|------------------------------|---------------------------|
| turn 2 | messages: 3   | estimated input tokens: 998  | 48                        |
|--------|---------------|------------------------------|---------------------------|
| turn 3 | messages: 5   | estimated input tokens: 1034 | 36                        |
|--------|---------------|------------------------------|---------------------------|
| turn 4 | messages: 7  | estimated input tokens: 1068  | 34                        |
|--------|---------------|------------------------------|---------------------------|
| turn 5 | messages: 9  | estimated input tokens: 1087  | 19                        |
|--------|---------------|------------------------------|---------------------------|
| turn 6 | messages: 11  | estimated input tokens: 1103 | 16                        |
|--------|---------------|------------------------------|---------------------------|


# Task 5:

1. Are the success messages the same 3 times in a row?

    - {"answer":"I don't have access to the catalogue information at this time, so I'm unable to tell you the borrowing period for a drill. Please check back later or contact the library directly!"}%
    - {"answer":"I don't have access to the catalogue information at this time, so I can't tell you the borrowing period for a drill. Please check with the library staff for those details!"}%             
    - {"answer":"I don't have access to the catalogue information at this time, so I can't tell you the borrowing period for a drill. Please contact the library directly for those details!"}%   

    A: The first sentence before the comma is the same but the wording of the second half changes but does maintain the same idea as far as a response goes.