from dataclasses import dataclass, asdict
@dataclass
class VirtualNetwork:
    ssid: str
    security: str = "WPA2"
    channel: int = 6
    signal_percent: int = 80
    bssid: str = "02:00:00:00:00:01"
    def to_dict(self): return asdict(self)
