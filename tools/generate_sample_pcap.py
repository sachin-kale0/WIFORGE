"""Create a tiny synthetic Ethernet PCAP for analyzer smoke tests."""
from scapy.all import Ether, IP, UDP, Raw, wrpcap
from pathlib import Path
out = Path(__file__).resolve().parents[1] / "samples" / "synthetic_demo.pcap"
out.parent.mkdir(exist_ok=True)
packets = [Ether()/IP(src="192.0.2.10",dst="198.51.100.20")/UDP(sport=12345,dport=53)/Raw(load=b"synthetic-demo")]
wrpcap(str(out), packets)
print(f"Wrote synthetic sample: {out}")
