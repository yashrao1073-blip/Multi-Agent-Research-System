import streamlit as st

from graph import graph

st.set_page_config(page_title="Research Studio", page_icon=":material/insights:", layout="wide")

AGENTS = {
    "research": ("Research", "Summarize source evidence", "search"),
    "analysis": ("Analysis", "Identify trends, risks and opportunities", "query_stats"),
    "verify": ("Verification", "Check claims against evidence", "fact_check"),
    "report": ("Reporting", "Prepare the research brief", "description"),
}

if "last_run" not in st.session_state:
    st.session_state.last_run = None

with st.sidebar:
    st.markdown("## Research Studio")
    st.caption("Business intelligence workspace")
    st.divider()
    st.markdown("### Workflow")
    for index, (name, description, icon) in enumerate(AGENTS.values(), 1):
        st.markdown(f":material/{icon}: **{index:02d} · {name}**")
        st.caption(description)
    st.divider()
    st.caption("LangGraph · Ollama")

st.caption("BUSINESS INTELLIGENCE / RESEARCH WORKSPACE")
st.title("Research Studio", icon=":material/insights:")
st.markdown("Turn source evidence into a structured business research brief.")

with st.container(border=True):
    st.subheader("Research brief", icon=":material/edit_note:")
    with st.form("brief"):
        question = st.text_area("Research question", height=90,
                                placeholder="Compare AWS, Azure and Google Cloud.")
        evidence = st.text_area("Source evidence with URLs", height=150,
                                placeholder="S1: Source title, relevant excerpt and URL...")
        submitted = st.form_submit_button("Generate report", type="primary",
                                          icon=":material/play_arrow:")

st.subheader("Agent workspace", icon=":material/account_tree:")
status_slot = st.empty()
progress_slot = st.empty()


def draw_agents(statuses):
    with status_slot.container():
        for column, (key, (name, description, icon)) in zip(st.columns(4), AGENTS.items()):
            with column, st.container(border=True):
                st.markdown(f":material/{icon}: **{name}**")
                status = statuses[key]
                st.badge(status, color={"Waiting": "gray", "Running": "blue",
                                        "Complete": "green", "Failed": "red"}[status])
                st.caption(description)


statuses = {key: "Waiting" for key in AGENTS}
if submitted and not question.strip():
    st.warning("Enter a research question.")
    submitted = False

if submitted:
    st.session_state.last_run = None
    statuses["research"] = "Running"
    draw_agents(statuses)
    progress = progress_slot.progress(0, text="Research is running")
    state = {"question": question.strip(), "attempts": 0,
             "sources": [{"id": "S1", "evidence": evidence.strip()}] if evidence.strip() else []}
    active = "research"
    completed = set()
    try:
        for update in graph.stream(state, stream_mode="updates"):
            for node, values in update.items():
                if node not in AGENTS:
                    continue
                state.update(values)
                completed.add(node)
                statuses[node] = "Complete"
                if node == "research":
                    active = "analysis"
                elif node == "analysis":
                    active = "verify"
                elif node == "verify":
                    active = "report" if state.get("approved") or state.get("attempts", 0) >= 3 else "research"
                    if active == "research":
                        for key in ("research", "analysis", "verify"):
                            statuses[key] = "Waiting"
                            completed.discard(key)
                else:
                    active = None
                if active:
                    statuses[active] = "Running"
                draw_agents(statuses)
                progress.progress(len(completed) / len(AGENTS),
                                  text=f"{AGENTS[active][0]} is running" if active else "Workflow complete")
        st.session_state.last_run = state
        progress_slot.success("Research workflow completed.")
    except Exception as exc:
        if active:
            statuses[active] = "Failed"
        draw_agents(statuses)
        progress_slot.error(f"Workflow stopped: {exc}. Check that Ollama is running.")
else:
    if st.session_state.last_run:
        for key in statuses:
            statuses[key] = "Complete"
        progress_slot.success("Research workflow completed.")
    draw_agents(statuses)

result = st.session_state.last_run
if result:
    st.subheader("Research results", icon=":material/article:")
    st.caption(f"Research attempts · {result.get('attempts', 0)}")
    report, findings, analysis, verification = st.tabs(
        ["Report", "Research findings", "Analysis", "Verification"])
    with report:
        with st.container(border=True):
            st.markdown(result.get("report", ""))
        st.download_button("Download report", result.get("report", ""),
                           "research_report.md", "text/markdown", icon=":material/download:")
    with findings:
        st.markdown(result.get("findings", ""))
    with analysis:
        st.markdown(result.get("analysis", ""))
    with verification:
        st.markdown(result.get("verification", ""))
else:
    st.info("Submit a research brief to see agent outputs here.")
