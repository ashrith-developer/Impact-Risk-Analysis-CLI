def answer_question(chunks):
    response = "Based on ERPNext Sales Invoice submission workflow:\n\n"
    for chunk in chunks:
        explanation = chunk.split("Explanation:")[-1].strip()
        response += f"- {explanation}\n\n"
    return response
