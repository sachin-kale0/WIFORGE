from simulator.networks import VirtualNetwork
from simulator.clients import make_clients
from datetime import datetime, timezone

class Simulator:
    SCENARIOS = {
        "basic":[VirtualNetwork("LAB-SECURE","WPA2",6,86)],
        "mixed":[VirtualNetwork("LAB-SECURE","WPA2",6,86),
                 VirtualNetwork("LAB-OPEN","OPEN",11,58,bssid="02:00:00:00:00:02"),
                 VirtualNetwork("LAB-MODERN","WPA3",1,72,bssid="02:00:00:00:00:03")],
        "open":[VirtualNetwork("LAB-OPEN","OPEN",11,64)]
    }
    def run(self, name="basic"):
        key = name.lower()
        if key not in self.SCENARIOS:
            raise ValueError(f"Unknown scenario '{name}'. Choose: {', '.join(self.SCENARIOS)}")
        networks = [n.to_dict() for n in self.SCENARIOS[key]]
        return {"status":"simulated","scenario":key,"generated_at":datetime.now(timezone.utc).isoformat(),
            "transmission":"none — synthetic data only","networks":networks,
            "clients":make_clients(3),"synthetic_events":[
                {"event":"discovery_complete","network_count":len(networks)},
                {"event":"client_association_simulated","client_count":3}]}
