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
Run on 02/12/2026 · commit e52a97f · temperature 0.3, top_p 0.9

- `build_store` 71 ms

**RESULTS:**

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


### Day 4 — tool-augmented

### Day 5 — hardened
