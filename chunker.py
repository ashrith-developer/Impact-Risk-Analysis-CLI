def build_chunks(classified_calls):
    chunks = []

    for func, domain in classified_calls:
        chunk = f"""
Workflow: ERPNext Sales Invoice
Phase: Submission
Domain: {domain}
Function: {func}

Explanation:
During Sales Invoice submission, ERPNext executes `{func}` as part of the `{domain}` responsibility.
"""
        chunks.append(chunk.strip())

    return chunks
