# Research Studio

A local multi-agent research assistant for market research, competitive
analysis and business intelligence. Four specialized agents collaborate through
LangGraph, use an Ollama model for reasoning, and present their work in a
Streamlit dashboard.

## What it does

- **Research** summarizes the source evidence you provide.
- **Analysis** identifies trends, competitors, opportunities and risks.
- **Verification** checks whether the analysis is supported by the evidence.
- **Reporting** produces a downloadable Markdown research brief.

The dashboard shows each agent's status and provides tabs for the report,
findings, analysis and verification. If verification fails, the workflow
retries up to three research passes. Reports with unresolved verification
issues are marked preliminary.

## Workflow

```text
Research question + source evidence
                |
             Research
                |
             Analysis
                |
           Verification
            /        \
         Retry      Report
                       |
                Markdown download
```

The agents share a typed state through LangGraph. Each agent uses the same
local Ollama model with role-specific instructions.

## Getting started

### Prerequisites

- Python 3.13 or newer
- Ollama installed and running
- uv, or pip as an alternative

### 1. Prepare Ollama

Download the model:

```powershell
ollama pull llama3.2
```

Check that Ollama is running:

```powershell
ollama list
```

If the server is not running, start it in a separate terminal:

```powershell
ollama serve
```

If the port is already in use, check `ollama list` first. The Ollama
desktop application may already be serving the model.

### 2. Install dependencies

From the project directory, using uv:

```powershell
uv sync
```

Alternatively, using pip on Windows:

```powershell
python -m venv .venv
./.venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
```

### 3. Launch the dashboard

```powershell
uv run streamlit run app.py
```

If you installed with pip, use:

```powershell
python -m streamlit run app.py
```

Open the local address printed by Streamlit in your browser.

## Using the dashboard

1. Enter a research question.
2. Paste relevant source excerpts and their URLs into **Source evidence with URLs**.
3. Select **Generate report**.
4. Follow the agent statuses and inspect the result tabs.
5. Select **Download report** to save the Markdown brief.

### Example input

**Research question**

```text
Analyze the Indian electric car market in 2024.
Summarize available sales figures, growth and limitations of the evidence.
```

**Source evidence with URLs**

```text
S1: IEA Global EV Outlook 2025
India recorded nearly 100,000 electric car sales in 2024,
representing approximately 2% of car sales.
URL: https://www.iea.org/reports/global-ev-outlook-2025/trends-in-electric-car-markets-2/
```

Paste actual evidence alongside each URL. The dashboard passes the supplied
text to the agents as one source record. Pasting a URL alone does not fetch
the page. The optional `tools/search.py` helper searches Wikipedia, but it is
not connected to the dashboard workflow.

## Project structure

```text
.
|-- agents/
|   |-- __init__.py
|   |-- research.py       # Summarizes supplied evidence
|   |-- analysis.py       # Produces business analysis
|   |-- verification.py   # Reviews support for claims
|   `-- report.py         # Writes the final brief
|-- tools/
|   |-- __init__.py
|   `-- search.py         # Optional Wikipedia search helper
|-- tests/
|   `-- test_dashboard.py # Simulated dashboard workflow test
|-- app.py                # Streamlit interface
|-- graph.py              # LangGraph routing and retry logic
|-- state.py              # Shared state definition
|-- model.py              # Ollama configuration
|-- main.py               # Command-line example
|-- requirements.txt
|-- pyproject.toml
`-- uv.lock
```

## Configuration

Edit `model.py` to change the model name, Ollama base URL or temperature.
The default model is `llama3.2` at `http://localhost:11434`. Pull any
replacement model with Ollama before using it.

## Troubleshooting

| Issue | What to check |
| --- | --- |
| Connection refused | Confirm Ollama is running and the base URL in `model.py` matches its address. |
| Port already in use | Run `ollama list`. An existing Ollama instance may already be running. |
| Model not found | Run `ollama pull llama3.2` or pull the model configured in `model.py`. |
| Report marked preliminary | Add relevant source excerpts and try again. Review the Verification tab for gaps. |
| Slow responses | Local model speed depends on available memory and hardware. Each pass makes multiple model calls. |

## Limitations

The agents rely on the evidence supplied in the form. Verification is an
LLM-assisted check and can miss errors or unsupported claims. Review the
original sources before using a report for important decisions.
