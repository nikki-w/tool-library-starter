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