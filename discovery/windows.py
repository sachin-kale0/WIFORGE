import re
from core.platform import run_command

def discover_windows():
    result = run_command(["netsh", "wlan", "show", "networks", "mode=bssid"])
    if result["returncode"] != 0:
        return {"status":"unavailable","platform":"Windows","networks":[],
                "message":result["stderr"].strip() or "netsh WLAN query failed; check WLAN service and adapter."}
    networks, current = [], None
    for raw in result["stdout"].splitlines():
        line = raw.strip()
        m = re.match(r"SSID\s+\d+\s*:\s*(.*)", line, re.I)
        if m:
            current = {"ssid":m.group(1) or "<hidden>","bssid":None,"channel":None,
                       "signal_percent":None,"security":None,"source":"Windows netsh"}
            networks.append(current); continue
        if current is None: continue
        for key, pattern, cast in [
            ("bssid",r"BSSID\s+\d+\s*:\s*(.+)",str),
            ("signal_percent",r"Signal\s*:\s*(\d+)%",int),
            ("channel",r"Channel\s*:\s*(\d+)",int),
            ("security",r"Authentication\s*:\s*(.+)",str)]:
            hit = re.search(pattern, line, re.I)
            if hit: current[key] = cast(hit.group(1).strip())
    return {"status":"ok","platform":"Windows","networks":networks,
            "message":f"Read {len(networks)} visible network entries."}
