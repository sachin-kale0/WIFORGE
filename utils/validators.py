from pathlib import Path
def validate_capture_path(value):
    p = Path(value).expanduser()
    if not p.exists(): raise FileNotFoundError(f"File does not exist: {p}")
    if not p.is_file(): raise ValueError("Capture path must point to a file.")
    if p.suffix.lower() not in (".pcap",".pcapng",".cap"): raise ValueError("Expected .pcap, .pcapng or .cap file.")
    return p
