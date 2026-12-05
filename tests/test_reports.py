import json
from reports.generator import ReportGenerator
def test_json_report(tmp_path):
    path=tmp_path/"report.json"
    ReportGenerator().write({"hello":"world"},str(path),"json")
    assert json.loads(path.read_text())["results"]["hello"]=="world"
def test_csv_report(tmp_path):
    path=tmp_path/"report.csv"
    ReportGenerator().write({"x":{"y":1}},str(path),"csv")
    assert "section,key,value" in path.read_text()
