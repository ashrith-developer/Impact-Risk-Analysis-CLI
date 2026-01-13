from extractor import extract_on_submit_calls
from classifier import classify_calls
from chunker import build_chunks
from index import VectorIndex
from qa import answer_question

calls = extract_on_submit_calls("sales_invoice.py")
classified = classify_calls(calls)
chunks = build_chunks(classified)

index = VectorIndex()
index.build(chunks)

print("\n=== ERPNext Sales Invoice Workflow Explorer (Local) ===\n")

while True:
    q = input("Ask a question (or 'exit'): ")
    if q.lower() == "exit":
        break

    retrieved = index.search(q)
    answer = answer_question(retrieved)

    print("\nAnswer:\n")
    print(answer)
    print("-" * 60)
