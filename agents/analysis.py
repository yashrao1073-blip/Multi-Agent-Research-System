from model import llm


def analysis_agent(state):
    response = llm.invoke(
        f"""You are a business intelligence analyst.
        Question: {state["question"]}
        Findings: {state["findings"]}

        Identify market trends, competitors, opportunities and risks.
        Cite source IDs and label assumptions.
        """
    )
    return {"analysis": response.content}
