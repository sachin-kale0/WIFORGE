# WIFORGE v1.0
**Wireless Security Analysis Framework** — a cross-platform, terminal-based defensive analysis and simulation tool.

## Features
- Passive nearby Wi-Fi discovery through Windows `netsh` or Linux NetworkManager `nmcli`.
- Offline PCAP/PCAPNG inspection with Scapy: packet/layer counts, 802.11 presence, EAPOL counts and timestamps.
- Handshake-related metadata reporting without password cracking or credential recovery.
- Synthetic Wi-Fi network/client simulator. It never transmits radio signals.
- Evidence-based security observations and JSON/TXT/CSV reports.
- Windows/Linux platform detection and graceful handling of missing utilities.

## Requirements
- Python 3.10 or newer.
- Windows 10/11: built-in WLAN service and a working Wi-Fi driver for discovery.
- Linux: NetworkManager `nmcli` for discovery. Install `network-manager` if appropriate for your distribution.
- Scapy for offline capture parsing. No adapter is required for offline analysis or simulation.

## Install — Windows PowerShell
```powershell
cd WIFORGE
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
If PowerShell blocks activation, use `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`.

## Install — Linux / Kali / Ubuntu
```bash
cd WIFORGE
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```
On Debian-based systems, if venv creation is unavailable: `sudo apt install python3-venv network-manager`.

## Run
```bash
python main.py                 # interactive menu
python main.py system          # OS and utility information
python main.py discover        # passive Wi-Fi discovery
python main.py analyze samples/synthetic_demo.pcap
python main.py simulate --scenario mixed
```
Supported simulator scenarios: `basic`, `mixed`, `open`.

## Sample capture
Regenerate the included synthetic Ethernet capture:
```bash
python tools/generate_sample_pcap.py
```
Analyze it with `python main.py analyze samples/synthetic_demo.pcap`. This sample intentionally does not contain 802.11 or EAPOL frames.

## Tests
```bash
pip install pytest
python -m pytest -q
```
Tests use mock discovery output and synthetic data; they do not need a Wi-Fi adapter or root privileges.

## Reports
Use menu option 07 to export the current session as JSON, TXT or CSV. Discovery can also export its result directly using a filename ending in `.json`, `.txt` or `.csv`.

## Troubleshooting
- **No discovery results:** confirm Wi-Fi is enabled, the adapter/driver works, and the OS WLAN service or NetworkManager is running.
- **`netsh` unavailable:** run on Windows with WLAN support and check the WLAN AutoConfig service.
- **`nmcli` unavailable:** install/use NetworkManager, or treat live discovery as unsupported on that host.
- **Permission denied:** use the normal OS network permissions required to view scan results; avoid running unrelated commands as administrator/root.
- **Scapy missing:** activate the project virtual environment and run `pip install -r requirements.txt`.
- **Invalid capture:** verify the file is a valid PCAP/PCAPNG and not a truncated or renamed unrelated file.
- **No EAPOL frames:** the supplied capture may not include wireless EAPOL traffic; this is not proof that a network has no handshake.

## Safety and scope
WIFORGE is intended for authorized defensive analysis and education. Discovery is passive and uses OS-provided scan results. Capture parsing is offline and read-only. Simulator output is synthetic. The project intentionally excludes deauthentication, packet injection, credential theft, password cracking, and unauthorized access.

## Known limitations
- Windows `netsh` and Linux `nmcli` expose different fields; channel/frequency/security details depend on OS and driver.
- Hidden SSIDs may appear with an empty name; BSSID visibility is OS-dependent.
- EAPOL frame counting is not a handshake-completeness verifier.
- Risk labels are conservative metadata observations, not a substitute for a full security audit.
- Hardware/driver combinations vary; test live discovery on the target host.
