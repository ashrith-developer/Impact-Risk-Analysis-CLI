from extractor import extract_on_submit_calls
from classifier import classify_calls
from chunker import build_chunks
from index import VectorIndex
from RAG_2.qa_llm import ask_with_llm

# Step 1: Extract workflow
calls = extract_on_submit_calls("sales_invoice.py")

# Step 2: Classify into business domains
classified = classify_calls(calls)

# Step 3: Build RAG chunks
chunks = build_chunks(classified)

# Step 4: Build semantic index
index = VectorIndex()
index.build(chunks)

print("\n=== ERPNext Sales Invoice Workflow Explorer (FREE LLM via Ollama) ===\n")

while True:
    q = input("Ask a question (or 'exit'): ")
    if q.lower() == "exit":
        break

    retrieved = index.search(q, top_k=5)
    answer = ask_with_llm(retrieved, q)

    print("\nAnswer:\n")
    print(answer)
    print("\n" + "-" * 60)
    