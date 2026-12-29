from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


class FakeGraph:
    def stream(self, state, stream_mode):
        assert stream_mode == "updates"
        yield {"research": {"findings": "Evidence summary", "attempts": 1}}
        yield {"analysis": {"analysis": "Market analysis"}}
        yield {"verify": {"verification": "PASS", "approved": True}}
        yield {"report": {"report": "Final brief"}}


def test_dashboard_workflow():
    app_path = Path(__file__).resolve().parents[1] / "app.py"
    with patch("graph.graph", FakeGraph()):
        app = AppTest.from_file(str(app_path)).run(timeout=30)
        assert not app.exception
        app.text_area[0].set_value("Compare cloud providers")
        app.text_area[1].set_value("S1: Example evidence")
        app.button[0].click().run(timeout=30)
        assert not app.exception
        assert app.session_state["last_run"]["report"] == "Final brief"
