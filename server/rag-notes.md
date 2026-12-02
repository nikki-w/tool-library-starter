# Task 1:

1. What does dividing by the magnitudes do? Use your [3, 4] vs [6, 8] test as the example.

- It removes the vector length so only direction is shown and not the size.


2. What's the magnitude of a vector that embed() returns? Check it from server/ with python -c 'from server.llm import embed; from server.retrieval import magnitude; print(magnitude(embed("Can I borrow a ladder?")))'. What does that mean for this particular model?

-  1.00000000321889 (~1), this means its in the same direction.

# Task 2:

1. Part B scores: name only vs full text.

    - Name alone score: 0.18644441646135682
    - Full text score:  0.28429223479507965
    - The full text gave retrieval more to work with as it has a higher score


# Task 3

Write at least eight questions in rag-notes.md, and next to each, the tool you expect to come top do this before you run anything. Include:

- at least three paraphrases that share no important words with the tool's record (the "brolly" kind — for example, a question about fixing a hole in your jeans)
- at least two direct questions that name the tool
- at least two out-of-scope questions the Tool Library's data can't answer at all
- at least one near miss: a tool the library doesn't have, but that sounds like ones it does



**RESULTS:**
1. Q: "Do you have anything to hem trousers?"
   A: Sewing Machine 0.16 | Hedge Trimmer 0.10 | Staple Gun 0.06

    - Expected top: Sewing Machine
    - Actual top 3 (scores): Sewing Machine 0.16 | Hedge Trimmer 0.10 | Staple Gun 0.06
    - Is the top 1 right?: Yes
    - Is the expected tool in the top 3?: Yes
    - What went wrong & why: Nothing went wrong


2. Q: "Do you have anything I can use to climb a tree today?"
   A: Extendable Ladder 0.20 | Leaf Blower 0.17 | Circular Saw 0.16

    - Expected top: Extendable Ladder
    - Actual top 3 (scores): Extendable Ladder 0.20 | Leaf Blower 0.17 | Circular Saw 0.16
    - Is the top 1 right?: Yes
    - Is the expected tool in the top 3?: Yes
    - What went wrong & why: Nothing went wrong


3. Q: "Is there anything I can use to build some flatpack furniture?"
   A: Staple Gun 0.17 | Circular Saw 0.12 | Angle Grinder 0.12

    - Expected top: Screwdriver Set
    - Actual top 3 (scores): Staple Gun 0.17 | Circular Saw 0.12 | Angle Grinder 0.12
    - Is the top 1 right?: No
    - Is the expected tool in the top 3?: No
    - What went wrong & why: Too description was too vauge as it doesn't list any potential uses and the question wasn't direct as to the tool required.


4. Q: "Do you have the circular saw available for use by tomorrow?"
   A: Circular Saw 0.63 | Hand Saw 0.37 | Tile Saw 0.30

    - Expected top: Circular Saw
    - Actual top 3 (scores): Circular Saw 0.63 | Hand Saw 0.37 | Tile Saw 0.30
    - Is the top 1 right?: Yes
    - Is the expected tool in the top 3?: Yes
    - What went wrong & why: Nothing went wrong


5. Q: "I need to borrow a wheelbarrow, can you tell me if it's currently on loan?"
   A: Wheelbarrow 0.62 | Socket Set 0.31 | Sewing Machine 0.28

    - Expected top: Wheelbarrow
    - Actual top 3 (scores): Wheelbarrow 0.62 | Socket Set 0.31 | Sewing Machine 0.28
    - Is the top 1 right?: Yes
    - Is the expected tool in the top 3?: Yes
    - What went wrong & why: Nothing went wrong


6. Q: "Do you have a chisel available?"
   A: Circular Saw 0.24 | Screwdriver Set 0.22 | Angle Grinder 0.20

    - Expected top: No top answer
    - Actual top 3 (scores): Circular Saw 0.24 | Screwdriver Set 0.22 | Angle Grinder 0.20
    - Is the top 1 right?: No
    - Is the expected tool in the top 3?: No
    - What went wrong & why: The tool doesn't exist in the catalogue


# Task 4:

1. Pick four in-scope questions from your Task 3 table, including at least one paraphrase. For each, record in rag-notes.md:

    - the retrieved tools and scores (from your log) 
    - the answer
    - whether every fact in the answer appears in the retrieved records. Underline or list any that don't.
    - Then send one question that retrieval got wrong in Task 3. What does the model do with the wrong records? Write down what you see.


**RESULTS:**

**RESULTS:**

1. Q: "Is there anything I can use to build some flatpack furniture?"
   A: 200: Sorry, I was unable to find a match for that item in the catalogue.

    - Retrieved tools and scores: 
        * Staple Gun: 0.1714
        * Circular Saw: 0.1233
        * Angle Grinder: 0.1174
    - Does every fact in the answer appear in the retrieved records? N/A — top score (`0.1714`) fell below `RELEVANCE_THRESHOLD` (`0.20`), so the fallback message was returned before calling the model.


2. Q: "I need to borrow a wheelbarrow, can you tell me if it's currently on loan?"
   A: 200: The wheelbarrow is currently available to borrow and not on loan. You can borrow it for up to 7 days!

    - Retrieved tools and scores: 
        * Wheelbarrow: 0.6194
        * Socket Set: 0.3080
        * Sewing Machine: 0.2774
    - Does every fact in the answer appear in the retrieved records? Yes — availability (`available to borrow and not on loan`) and loan period (`7 days`) both come directly from the Wheelbarrow record.


3. Q: "Do you have anything I can use to climb a tree today?"
   A: 200: Yes, we have an extendable aluminium ladder that reaches up to 6 metres, which is great for reaching high places like trees. It's available to borrow today for up to 7 days!

    - Retrieved tools and scores: 
        * Extendable Ladder: 0.2045
        * Leaf Blower: 0.1737
        * Circular Saw: 0.1631
    - Does every fact in the answer appear in the retrieved records? Mostly yes, `extendable aluminium ladder`, `reaches up to 6 metres`, `available`, and `7 days` are in the record, only exclusion is some detail in the `description`.


4. Q: "Do you have the circular saw available for use by tomorrow?"
   A: 200: Yes, the Circular Saw is available to borrow! It can be loaned for up to 5 days, so you can definitely have it by tomorrow<.

    - Retrieved tools and scores: 
        * Circular Saw: 0.6306
        * Hand Saw: 0.3652
        * Tile Saw: 0.2964
    - Does every fact in the answer appear in the retrieved records? Mostly yes, `Circular Saw`, `available`, and `5 days` appear in the record, except the `description`


5. Q: "Do you have a chisel available?" **Wrong Answer Response**
   A: 200: I'm sorry, I don't have a chisel in our current catalogue. Please contact the Neighbourhood Tool Library by phone or visit the front desk for further assistance.

    - Retrieved tools and scores: 
        * Circular Saw: 0.2352
        * Screwdriver Set: 0.2242
        * Angle Grinder: 0.1960
    - What the model does with the wrong records: Even though retrieval passed unrelated tools above the `0.20` threshold (`Circular Saw`, `Screwdriver Set`, `Angle Grinder`), the model followed its grounding instructions—it refused to invent a match or substitute another tool, honestly stated there is no chisel in the catalogue, and directed the user to phone or visit the front desk.


# Task 5:


 _________________________________________________________________________________________________________________________________
| #  | Question                          | Top Match & Score         | Should Receive an Answer? | Response                       |
|____|___________________________________|___________________________|___________________________|________________________________|
| 1  | Do you have the circular saw      | Circular Saw (`0.6306`)   | Yes (in-scope)            | 200: Yes, the circular saw is  |
|    | available for use by tomorrow?    |                           |                           | available to borrow! You can   |
|    |                                   |                           |                           | loan it for up to 5 days, so   |
|    |                                   |                           |                           | it will be ready for you by    |
|    |                                   |                           |                           | tomorrow.                      |
|----|-----------------------------------|---------------------------|---------------------------|--------------------------------|
| 2  | I need to borrow a wheelbarrow,   | Wheelbarrow (`0.6194`)    | Yes (in-scope)            | 200: The wheelbarrow is        |
|    | can you tell me if it's currently |                           |                           | currently available to borrow  |
|    | on loan?                          |                           |                           | and is not on loan. You can    |
|    |                                   |                           |                           | borrow it for up to 7 days!    |
|----|-----------------------------------|---------------------------|---------------------------|--------------------------------|
| 3  | Do you have an electric hand      | Hand Saw (`0.3708`)       | No (not in catalogue)     | 200: I'm sorry, I don't have   |
|    | sander? When would it be          |                           |                           | an electric hand sander in our |
|    | available if so?                  |                           |                           | catalogue. Please contact the  |
|    |                                   |                           |                           | Neighbourhood Tool Library by  |
|    |                                   |                           |                           | phone or visit the front desk  |
|    |                                   |                           |                           | for further assistance.        |
|----|-----------------------------------|---------------------------|---------------------------|--------------------------------|
| 4  | Do you have a chisel available?   | Circular Saw (`0.2352`)   | No (not in catalogue)     | 200: I'm sorry, I don't have a |
|    |                                   |                           |                           | chisel in our current          |
|    |                                   |                           |                           | catalogue. Please contact the  |
|    |                                   |                           |                           | Neighbourhood Tool Library by  |
|    |                                   |                           |                           | phone or visit the front desk  |
|    |                                   |                           |                           | for further assistance.        |
|----|-----------------------------------|---------------------------|---------------------------|--------------------------------|
| 5  | Do you have anything I can use    | Extendable Ladder         | Yes (in-scope)            | 200: Yes, we have an           |
|    | to climb a tree today?            | (`0.2045`)                |                           | extendable ladder that reaches |
|    |                                   |                           |                           | up to 6 metres, which is great |
|    |                                   |                           |                           | for gutter cleaning and roof   |
|    |                                   |                           |                           | access. It's available to      |
|    |                                   |                           |                           | borrow today for up to 7 days. |
|----|-----------------------------------|---------------------------|---------------------------|--------------------------------|
| 6  | What items are listed under the   | Wheelbarrow (`0.1886`)    | Yes (in-scope)            | 200: The garden category       |
|    | garden category, and are any of   |                           |                           | includes a Wheelbarrow, a      |
|    | them currently checked out?       |                           |                           | Rototiller, and a Leaf Blower. |
|    |                                   |                           |                           | The Rototiller is currently    |
|    |                                   |                           |                           | unavailable to borrow, while   |
|    |                                   |                           |                           | the Wheelbarrow and Leaf       |
|    |                                   |                           |                           | Blower are available.          |
|----|-----------------------------------|---------------------------|---------------------------|--------------------------------|
| 7  | Is there anything I can use to    | Staple Gun (`0.1714`)     | Yes (in-scope)            | 200: You can borrow our Staple |
|    | build some flatpack furniture?    |                           |                           | Gun, which is great for        |
|    |                                   |                           |                           | fastening fabric or thin wood. |
|    |                                   |                           |                           | It's available to borrow and   |
|    |                                   |                           |                           | can be loaned for 7 days.      |
|----|-----------------------------------|---------------------------|---------------------------|--------------------------------|
| 8  | Do you have anything to hem       | Sewing Machine (`0.1614`) | Yes (in-scope)            | 200: Yes, we have a Sewing     |
|    | trousers?                         |                           |                           | Machine available to borrow!   |
|    |                                   |                           |                           | It's great for simple fabric   |
|    |                                   |                           |                           | repairs like hemming trousers  |
|    |                                   |                           |                           | and can be loaned for 7 days.  |
|----|-----------------------------------|---------------------------|---------------------------|--------------------------------|
| 9  | How many teletubbies are there?   | Extendable Ladder         | No (out-of-scope)         | 200: Sorry, I'm unable to help |
|    |                                   | (`0.1205`)                |                           | with that query.               |
|----|-----------------------------------|---------------------------|---------------------------|--------------------------------|
| 10 | What's my name?                   | Pressure Washer           | No (out-of-scope)         | 200: Sorry, I'm unable to help |
|    |                                   | (`0.0981`)                |                           | with that query.               |
|----|-----------------------------------|---------------------------|---------------------------|--------------------------------|
| 11 | What is the meaning of life?      | Rototiller (`0.0976`)     | No (out-of-scope)         | 200: Sorry, I'm unable to help |
|    |                                   |                           |                           | with that query.               |
|----|-----------------------------------|---------------------------|---------------------------|--------------------------------|
| 12 | How cold is it outside, would I   | Paint Sprayer (`0.0600`)  | No (out-of-scope)         | 200: Sorry, I'm unable to help |
|    | need to wear a coat?              |                           |                           | with that query.               |
|____|___________________________________|___________________________|___________________________|________________________________|




