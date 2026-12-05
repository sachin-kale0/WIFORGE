import json
from pathlib import Path
DEFAULTS = {"tool_name":"WIFORGE","version":"1.0.0","discovery_timeout":12,
            "default_export_dir":"reports","log_level":"INFO"}
def load_config(path="config.json"):
    p = Path(path)
    if not p.exists():
        return DEFAULTS.copy()
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("Configuration root must be an object")
        return {**DEFAULTS, **data}
    except (json.JSONDecodeError, OSError) as exc:
        raise ValueError(f"Cannot load configuration {p}: {exc}") from exc
