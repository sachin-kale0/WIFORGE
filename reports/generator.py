import csv, json
from pathlib import Path
from datetime import datetime, timezone
from core.platform import system_info

class ReportGenerator:
    def build(self, data):
        return {"tool":"WIFORGE","version":"1.0.0","scan_date_utc":datetime.now(timezone.utc).isoformat(),
                "system":system_info(),"results":data}
    def write(self, data, path, fmt="json"):
        p = Path(path).expanduser()
        p.parent.mkdir(parents=True, exist_ok=True)
        report = self.build(data)
        fmt = fmt.lower()
        if fmt == "json":
            p.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        elif fmt == "txt":
            lines = ["WIFORGE Wireless Security Analysis Report", f"Generated: {report['scan_date_utc']}",
                     f"System: {report['system']['os']} {report['system']['os_release']}", "",
                     json.dumps(data, indent=2, ensure_ascii=False)]
            p.write_text("\\n".join(lines), encoding="utf-8")
        elif fmt == "csv":
            with p.open("w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f); writer.writerow(["section","key","value"])
                for section, value in data.items():
                    if isinstance(value, dict):
                        for key, val in value.items(): writer.writerow([section,key,json.dumps(val,ensure_ascii=False)])
                    else: writer.writerow([section,"value",json.dumps(value,ensure_ascii=False)])
        else: raise ValueError("Format must be json, txt, or csv.")
        return str(p)
    def export(self, data, path):
        suffix = Path(path).suffix.lower()
        fmt = {".json":"json",".txt":"txt",".csv":"csv"}.get(suffix)
        if not fmt: raise ValueError("Export filename must end in .json, .txt, or .csv")
        return self.write(data,path,fmt)
