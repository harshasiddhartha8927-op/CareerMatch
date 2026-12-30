from streamlit.testing.v1 import AppTest


def test_app_runs_at_extremes():
    for value in (0, 5, 10):
        at = AppTest.from_file("app.py", default_timeout=60).run()
        for slider in at.sidebar.slider:
            slider.set_value(value)
        at.run()
        assert not at.exception
        for want in (50, 95, 100):
            at.slider(key="want").set_value(want).run()
            assert not at.exception


def test_prototype_start():
    at = AppTest.from_file("app.py", default_timeout=60).run()
    assert at.metric[0].value == "92.93%"
    assert sorted(h.value[:6] for h in at.header if h.value.startswith("Step")) == [f"Step {i}" for i in range(1, 6)]
    assert "cannot reach 95%" in at.error[0].value


def test_growth_planner_shows_actionable_skill_advice():
    at = AppTest.from_file("app.py", default_timeout=60).run()
    assert any("Build a small project" in item.value for item in at.markdown)
    assert any("Suggested first milestone" in item.value for item in at.info)
