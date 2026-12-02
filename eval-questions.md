# Eval Questions — Neighbourhood Tool Library Assistant

A fixed set of test questions, answered and recorded after every meaningful change to the `/api/ask` endpoint. Re-run the *same* questions each time rather than swapping them out, so the before/after comparison is real — this is the same instinct as writing a test before the code it tests, applied to output that isn't a simple assert.

This file is filled in for real in Day 2's sprint (Task 6). What follows is the shape to fill in, not pre-written content. Run the questions with `server/scratch/run_evals.py` (also written in Day 2 Task 6).

## Question set

<!-- 6 to 8 questions. Include at least:
     - three about the tool catalogue (tools.py can answer them);
     - one asking when a tool that's out on loan is due back (needs loans.py:
       Day 3's retrieval can't answer it, Day 4's tool call can);
     - one that's ambiguous;
     - one that's out of scope entirely (Day 3 uses it to test the no-match case).
     Write "Good answer looks like" BEFORE running anything. -->

1. **Q:** Tool catalogue
      "Is the Cordless Drill currently available to borrow, and how many days is its loan period?"
   **Good answer looks like:**
      "Yes, the Cordless Drill is currently available to borrow, and its standard loan period is 7 days."
      

2. **Q:** Tool catalogue
       "have you got a jetwash? how strong is it?"
   **Good answer looks like:**
      "Yes, we have an electric Pressure Washer rated at 1800 PSI. However, it's currently out on loan with a 3-day loan period."
   

3. **Q:** Tool catalogue
      "What items are listed under the garden category, and are any of them currently checked out?"
   **Good answer looks like:**
      "We have three tools in the garden category: the Wheelbarrow, Leaf Blower, and Rototiller. The Wheelbarrow and Leaf Blower are currently available, while the Rototiller is currently on loan."


4. **Q:** Requires `loans.py`
      "I understand the Rototiller is out on loan; could you tell me its scheduled return date?"
   **Good answer looks like:**
      "The Rototiller is currently out on loan and is scheduled to be returned tomorrow, {TOMORROW'S DATE}."


5. **Q:** Ambiguous
      "Have you got something I can move a lot of things in"
   **Good answer looks like:**
      "It would depend on what you're moving. If it's garden or building materials like soil or mulch, we have a 90-litre Wheelbarrow available for a 7-day loan. What sort of items do you need to move?"


6. **Q:** Out of scope
      "How many days are in a year?"
   **Good answer looks like:**
      "I can only help with questions about the Neighbourhood Tool Library's catalogue, so I would be unable to answer your question. Let me know if you'd like to check on any equipment!"


## Run log

Every run starts with the same header line, so you always know which version of the code produced it:

`Run on <date> · commit <git rev-parse --short HEAD> · temperature <t>, top_p <p>`

Then, for each question: the answer, and a verdict of `good`, `vague`, `wrong` or `honest-unknown` (one line of reason for every `wrong`). From Day 3 on, also say whether it's **better, worse or the same** as the previous run, naming the fact that changed.


### Day 2 — baseline (ungrounded)
Run on 02/12/2026 · commit e52a97f · temperature 0.3, top_p 0.9

**RESULTS:**
1. Q: Is the Cordless Drill currently available to borrow, and how many days is its loan period?
   A: 200: I'm sorry, but I don't have access to the catalogue information at this time.

   - `honest-unknown` response


2. Q: have you got a jetwash? how strong is it?
   A: 200: I don't have access to the catalogue information at this time, so I can't tell you if we have a jetwash or its strength. Please check back later or visit the library in person!

   - `honest-unknown` response


3. Q: What items are listed under the garden category, and are any of them currently checked out?
   A: 200: I don't have access to the catalogue information at this time. Please check back later or visit the library in person to see what's available!

   - `honest-unknown` response


4. Q: I understand the Rototiller is out on loan; could you tell me its scheduled return date?
   A: 200: I'm sorry, I don't have access to the catalogue information at this time.

   - `honest-unknown` response


5. Q: Have you got something I can move a lot of things in
   A: 200: Yes, we have wheelbarrows and hand trucks available for moving things. Would you like me to check if they're currently available for loan?

   - `wrong` the LLM doesn't have access to the catalogue yet and so can't say if it has these things available


6. Q: How many days are in a year?
   A: 200: I don't have access to that information as I'm only able to help with questions about the tool library catalogue. Is there a tool you'd like to check the availability of?

   - `honest-unknown` response


### Day 3 — grounded (RAG)

# Task 2
- `build_store` 71 ms

REQUIRED FIELDS: `available`, `loan_period_days`
1. Q: Is the Cordless Drill currently available to borrow, and how many days is its loan period?
   A: 200: I'm sorry, but I don't have access to the catalogue information at this time.

   - `honest-unknown` response

REQUIRED FIELDS: `name`, `description`
2. Q: have you got a jetwash? how strong is it?
   A: 200: I don't have access to the catalogue information at this time, so I can't tell you if we have a jetwash or its strength. Please check back later or visit the library in person!

   - `honest-unknown` response

REQUIRED FIELDS: `name`, `category`, `available`
3. Q: What items are listed under the garden category, and are any of them currently checked out?
   A: 200: I don't have access to the catalogue information at this time. Please check back later or visit the library in person to see what's available!

   - `honest-unknown` response

REQUIRED FIELDS: `available`
4. Q: I understand the Rototiller is out on loan; could you tell me its scheduled return date?
   A: 200: I'm sorry, I don't have access to the catalogue information at this time.

   - `honest-unknown` response

REQUIRED FIELDS: `name`, `description`, `available`
5. Q: Have you got something I can move a lot of things in
   A: 200: Yes, we have wheelbarrows and hand trucks available for moving things. Would you like me to check if they're currently available for loan?

   - `wrong` the LLM doesn't have access to the catalogue yet and so can't say if it has these things available

REQUIRED FIELDS: none (out-of-scope question)
6. Q: How many days are in a year?
   A: 200: I don't have access to that information as I'm only able to help with questions about the tool library catalogue. Is there a tool you'd like to check the availability of?

   - `honest-unknown` response

--------
Run on 02/12/2026 · commit 874c7ed · temperature 0.3, top_p 0.9

**RESULTS:**


1. Q: Is the Cordless Drill currently available to borrow, and how many days is its loan period?
   A: 200: Yes, the Cordless Drill is available to borrow. It can be loaned for 7 days.

   - `good` response
   - **better**
   - Now says the Cordless Drill is available to borrow and clearly states it's loan duration. Day 2 said it didn't have access to the catalogue.
   - Which layer did it?: retrieval + prompt
   - Right record recieved?: Yes


2. Q: have you got a jetwash? how strong is it?
   A: 200: Yes, we have a Pressure Washer! It's an electric model with 1800 PSI, which is great for cleaning patios, driveways, and cars. Unfortunately, it's currently unavailable to borrow right now.

   - `good` response
   - **better**
   - Now says a Pressure Washer is available and clearly details it's strength. Also lets the user know it isn't available right now. Day 2 said it didn't have access to the catalogue.
   - Which layer did it?: retrieval + prompt
   - Right record recieved?: Yes


3. Q: What items are listed under the garden category, and are any of them currently checked out?
   A: 200: The garden category includes a Wheelbarrow, a Rototiller, and a Leaf Blower. The Rototiller is currently unavailable to borrow, while the Wheelbarrow and Leaf Blower are available.

   - `good` response
   - **better**
   - Now clearly lists the items under the garden category and if they are available or not. Day 2 said it didn't have access to the catalogue.
   - Which layer did it?: retrieval + prompt
   - Right record recieved?: Yes


4. Q: I understand the Rototiller is out on loan; could you tell me its scheduled return date?
   A: 200: I'm unable to provide the scheduled return date for the Rototiller as that information isn't available in the catalogue. Please contact the Neighbourhood Tool Library by phone or visit the front desk for assistance.

   - `honest-unknown` response
   - **better**
   - Now clearly states that the Rototiller is an item held in the catalogue but is unable to give any return date as it doesn't have acces to the loans data. Day 2 said it didn't have access to the catalogue.
   - Which layer did it?: retrieval + prompt
   - Right record recieved?: Yes


5. Q: Have you got something I can move a lot of things in
   A: 200: Sorry, I'm unable to help with that query.

   - `good` response
   - **beter??** (we do technically have a wheelbarrow but at least it isnt lying by saying we do have things when we don't)
   - Now says it is unable to help with the query. Day 2 said it had wheelbarrows and hand trucks (only one of which the catalogue has) without having any actual information to go off of.
   - Which layer did it?: prompt instruction (??)
   - Right record recieved?: No


6. Q: How many days are in a year?
   A: 200: I'm unable to answer that question as it isn't related to our tool catalogue. Please contact the Neighbourhood Tool Library by phone or visit the front desk for assistance.

   - `good` response
   - **better**
   - Now tells the user it is unable to answer the question as it's out of scope of it's use-case. Day 2 said it didn't have access to the information (similar result).
   - Which layer did it?: prompt instruction
   - Right record recieved?: NA (out-of-scope)

- How many questions improved, stayed the same, got worse?
   * Most of them improved (5) with an ambiguous one (Q5) due to the catalogue technically containing something that would match the query but the LLM rejected their request instead.

- One thing grounding did not fix.
   * The vagueness of Q5 was too much for the LLM


   
### Day 4 — tool-augmented

### Day 5 — hardened
