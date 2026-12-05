from assessment.risk import SecurityAssessment
def test_open_network_flagged():
    result=SecurityAssessment().assess({"networks":[{"ssid":"lab","security":"OPEN"}]})
    assert result["observations"][0]["risk"]=="high"
def test_unknown_security_not_called_vulnerable():
    result=SecurityAssessment().assess({"networks":[{"ssid":"lab","security":""}]})
    assert result["observations"][0]["risk"]=="unknown"
