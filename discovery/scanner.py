import platform
from discovery.windows import discover_windows
from discovery.linux import discover_linux
from core.logger import get_logger

class DiscoveryScanner:
    def __init__(self): self.log = get_logger("wiforge.discovery")
    def discover(self):
        os_name = platform.system()
        if os_name == "Windows": result = discover_windows()
        elif os_name == "Linux": result = discover_linux()
        else: result = {"status":"unsupported","platform":os_name,"networks":[],
                        "message":"Discovery is currently supported on Windows and Linux."}
        self.log.info("Discovery status=%s networks=%s", result["status"], len(result["networks"]))
        return result
