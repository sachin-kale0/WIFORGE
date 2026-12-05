import platform
import shutil
import subprocess

def run_command(command, timeout=12):
    """Run a read-only OS utility and return a normalized result."""
    try:
        p = subprocess.run(command, capture_output=True, text=True, timeout=timeout, check=False)
        return {"returncode": p.returncode, "stdout": p.stdout, "stderr": p.stderr}
    except FileNotFoundError:
        return {"returncode": 127, "stdout": "", "stderr": f"Command not found: {command[0]}"}
    except subprocess.TimeoutExpired:
        return {"returncode": 124, "stdout": "", "stderr": "Command timed out"}

def system_info():
    os_name = platform.system()
    utilities = ["netsh"] if os_name == "Windows" else ["nmcli", "iw"]
    return {
        "os": os_name, "os_release": platform.release(), "architecture": platform.machine(),
        "python": platform.python_version(),
        "wireless_utilities": {name: shutil.which(name) for name in utilities},
        "note": "Interface availability depends on OS drivers, permissions and hardware."
    }
