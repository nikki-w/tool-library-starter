# PRE_WORK FILE
from server.llm import embed

vector = embed("Can I borrow a ladder?")
print("How many numbers:", len(vector))
print("The first five:", vector[:5])