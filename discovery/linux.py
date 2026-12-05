from core.platform import run_command

def discover_linux():
    # nmcli provides passive scan results and works without monitor mode.
    res = run_command(["nmcli", "-t", "-f", "SSID,BSSID,CHAN,FREQ,SIGNAL,SECURITY", "dev", "wifi", "list"])
    if res["returncode"] != 0:
        return {"status":"unavailable","platform":"Linux","networks":[],
                "message":res["stderr"].strip() or "nmcli unavailable; install NetworkManager or use a supported desktop environment."}
    networks = []
    for line in res["stdout"].splitlines():
        # nmcli escapes colons and backslashes in terse output.
        fields, buf, escaped = [], "", False
        for ch in line:
            if escaped: buf += ch; escaped = False
            elif ch == "\\": escaped = True
            elif ch == ":": fields.append(buf); buf = ""
            else: buf += ch
        fields.append(buf)
        if len(fields) < 6: continue
        ssid,bssid,channel,freq,signal,security = fields[:6]
        def number(v):
            try: return int(v)
            except (TypeError, ValueError): return None
        networks.append({"ssid":ssid or "<hidden>","bssid":bssid or None,
            "channel":number(channel),"frequency":freq or None,
            "signal_percent":number(signal),"security":security or "unknown",
            "source":"NetworkManager nmcli"})
    return {"status":"ok","platform":"Linux","networks":networks,
            "message":f"Read {len(networks)} visible network entries."}
