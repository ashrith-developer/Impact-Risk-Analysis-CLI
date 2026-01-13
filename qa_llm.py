import subprocess
import textwrap

def ask_with_llm(context_chunks, question):
    context = "\n\n".join(context_chunks)

    prompt = textwrap.dedent(f"""
    You are an assistant helping a developer understand ERPNext internals.

    Use ONLY the context below.
    Do not invent behavior.
    Explain clearly in business terms.
    Mention relevant domains and functions.

    CONTEXT:
    {context}

    QUESTION:
    {question}

    ANSWER:
    """)

    result = subprocess.run(
        ["ollama", "run", "llama3"],
        input=prompt,
        text=True,
        capture_output=True
    )

    return result.stdout.strip()
