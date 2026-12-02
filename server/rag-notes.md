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


