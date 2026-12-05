from discovery.scanner import DiscoveryScanner
from analyzer.pcap import PcapAnalyzer
from handshake.metadata import HandshakeMetadataAnalyzer
from simulator.scenarios import Simulator
from assessment.risk import SecurityAssessment
from reports.generator import ReportGenerator
from core.config import load_config

class WiforgeEngine:
    def __init__(self):
        self.config = load_config()
        self.discovery = DiscoveryScanner()
        self.analyzer = PcapAnalyzer()
        self.handshake = HandshakeMetadataAnalyzer()
        self.simulator = Simulator()
        self.assessment = SecurityAssessment()
        self.reports = ReportGenerator()
        self.last_discovery = self.last_analysis = self.last_simulation = self.last_assessment = None
