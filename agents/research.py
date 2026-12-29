from model import llm

def research_agent(state):
    sources = state.get("sources", [])

    response = llm.invoke(
        f"""You are a market research agent.
        Research question: {state["question"]}
        Available source evidence: {sources}

        Summarize relevant evidence. Cite source IDs.
        Do not invent facts or sources.
        """
    )

    return {
        "findings": response.content,
        "attempts": state.get("attempts", 0) + 1
    }