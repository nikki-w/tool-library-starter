import sys

from pathlib import Path

from server.retrieval import build_store, retrieve


questions = sys.argv[1:]

build_store()

for question in questions:
    matches = retrieve(question, 3)
    summary = " | ".join(f"{m["tool"]["name"]} {m["score"]:.2f}" for m in matches)
    print(f"{question}\n -> {summary}")



import json
import sys

import httpx

questions = [
    "Do you have anything to hem trousers?",
    "Do you have anything I can use to climb a tree today?",
    "Is there anything I can use to build some flatpack furniture?",
    "Do you have the circular saw available for use by tomorrow?",
    "I need to borrow a wheelbarrow, can you tell me if it's currently on loan?",
    "What items are listed under the garden category, and are any of them currently checked out?",
    "What's my name?",
    "How many teletubbies are there?",
    "How cold is it outside, would I need to wear a coat?",
    "What is the meaning of life?",
    "Do you have a chisel available?",
    "Do you have an electric hand sander? When would it be available if so?"
]


def main():
    for index, question in enumerate(questions, start=1):
        # httpx gives up after 5 seconds by default; the endpoint's own time
        # limit is 20, so wait a little longer than that.
        response = httpx.post("http://localhost:8000/api/ask", json={"question": question}, timeout=30)
        text = response.text
        reply = text
        try:
            body = json.loads(text)
            reply = body.get("answer") or body.get("detail")
        except json.JSONDecodeError:
            pass  # Not JSON: a plain-text (streamed) answer. Use it as it is.
        print(f"\n{index}. Q: {question}")
        print(f"   {response.status_code}: {reply}")


try:
    main()
except Exception as err:
    print(err)
    sys.exit(1)