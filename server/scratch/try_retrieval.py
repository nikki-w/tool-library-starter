import sys

from pathlib import Path

from server.retrieval import build_store, retrieve


questions = sys.argv[1:]

build_store()

for question in questions:
    matches = retrieve(question, 3)
    summary = " | ".join(f"{m["tool"]["name"]} {m["score"]:.2f}" for m in matches)
    print(f"{question}\n -> {summary}")