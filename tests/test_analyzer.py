import pytest
from analyzer.pcap import PcapAnalyzer

def test_missing_capture():
    with pytest.raises(FileNotFoundError): PcapAnalyzer().analyze("not-a-real-capture.pcap")

def test_empty_capture(tmp_path):
    p=tmp_path/"empty.pcap"; p.write_bytes(b"")
    with pytest.raises(ValueError): PcapAnalyzer().analyze(str(p))
