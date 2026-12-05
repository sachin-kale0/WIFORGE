from simulator.scenarios import Simulator
def test_simulator_is_synthetic():
    result=Simulator().run("mixed")
    assert result["transmission"].startswith("none")
    assert len(result["networks"])==3
def test_bad_scenario():
    try: Simulator().run("not-real")
    except ValueError: return
    assert False
