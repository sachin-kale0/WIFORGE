from pathlib import Path
from datetime import datetime, timezone
from analyzer.packets import packet_summary
from analyzer.statistics import summarize_packets

class PcapAnalyzer:
    def analyze(self, path):
        p = Path(path).expanduser()
        if not p.is_file(): raise FileNotFoundError(f"Capture file not found: {p}")
        if p.stat().st_size == 0: raise ValueError("Capture file is empty.")
        try:
            from scapy.utils import PcapReader
            from scapy.layers.dot11 import Dot11
            from scapy.layers.eap import EAPOL
        except ImportError as exc:
            raise RuntimeError("Scapy is required. Install dependencies with: pip install -r requirements.txt") from exc
        records, eapol_count, dot11_count, malformed = [], 0, 0, 0
        first_ts = last_ts = None
        try:
            with PcapReader(str(p)) as reader:
                for packet in reader:
                    try:
                        record = packet_summary(packet)
                        ts = float(packet.time)
                        record["timestamp"] = datetime.fromtimestamp(ts, timezone.utc).isoformat()
                        first_ts = ts if first_ts is None else min(first_ts, ts)
                        last_ts = ts if last_ts is None else max(last_ts, ts)
                        if packet.haslayer(Dot11):
                            dot11_count += 1
                            record["dot11_type"] = int(packet[Dot11].type)
                            record["dot11_subtype"] = int(packet[Dot11].subtype)
                        if packet.haslayer(EAPOL): eapol_count += 1
                        records.append(record)
                    except Exception:
                        malformed += 1
        except Exception as exc:
            raise ValueError(f"Unable to read capture (invalid or unsupported PCAP/PCAPNG): {exc}") from exc
        stats = summarize_packets(records)
        return {"status":"ok","file":p.name,"file_size_bytes":p.stat().st_size,
            "packet_count":len(records),"dot11_packet_count":dot11_count,
            "eapol_frame_count":eapol_count,"malformed_packet_count":malformed,
            "first_packet_utc":datetime.fromtimestamp(first_ts,timezone.utc).isoformat() if first_ts is not None else None,
            "last_packet_utc":datetime.fromtimestamp(last_ts,timezone.utc).isoformat() if last_ts is not None else None,
            **stats,"limitations":["Only packets present in the supplied capture can be analyzed.",
            "A packet capture alone may not contain enough context to determine network security or handshake completeness."]}
