from model import llm


def verification_agent(state):
    response = llm.invoke(
        f"""Check whether the analysis is supported by the supplied evidence.
        Evidence: {state.get("sources", [])}
        Analysis: {state["analysis"]}
        Start with PASS or FAIL on the first line.
        Explain unsupported claims and missing evidence.
        """
    )
    text = response.content.strip()
    first_line = text.splitlines()[0] if text else ""
    return {"verification": text, "approved": first_line == "PASS"}
