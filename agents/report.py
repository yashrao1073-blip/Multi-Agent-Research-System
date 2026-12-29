from model import llm


def report_agent(state):
    response = llm.invoke(
        f"""Write a Markdown business research report.
        Question: {state["question"]}
        Analysis: {state["analysis"]}
        Verification: {state["verification"]}
        Sources: {state.get("sources", [])}
        Include an executive summary, market overview, competitive landscape,
        opportunities, risks, recommendations and references.
        Cite source IDs. Omit unsupported claims and state limitations.
        """
    )
    prefix = "" if state.get("approved") else "**Preliminary report — verification incomplete.**\n\n"
    return {"report": prefix + response.content}
