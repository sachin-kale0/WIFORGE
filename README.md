# WIFORGE v1.0

**Wireless Security Analysis Framework**

A cross-platform, terminal-based defensive Wi-Fi security analysis and simulation tool built with Python.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey)](#requirements)
[![License](https://img.shields.io/badge/License-See%20LICENSE-green)](LICENSE)

---

## Overview

WIFORGE is a defensive wireless security analysis framework designed for cybersecurity learners, developers, and authorized security researchers.

It provides passive Wi-Fi discovery, offline packet analysis, handshake metadata inspection, wireless network simulation, and security reporting through a terminal-based interface.

## Features

- **Passive Wi-Fi Discovery:** Discover nearby Wi-Fi networks using Windows `netsh` or Linux NetworkManager `nmcli`.
- **Offline PCAP/PCAPNG Analysis:** Inspect packet and protocol-layer counts, 802.11 presence, EAPOL counts, and timestamps using Scapy.
- **Handshake Metadata Inspection:** Analyze handshake-related metadata without password cracking or credential recovery.
- **Wireless Network Simulator:** Generate synthetic Wi-Fi network and client scenarios without transmitting radio signals.
- **Security Assessment:** Generate evidence-based security observations and defensive recommendations.
- **Report Generation:** Export reports in JSON, TXT, and CSV formats.
- **Cross-Platform Support:** Detect Windows/Linux environments and gracefully handle missing utilities.

## Project Structure

```text
WIFORGE/
│
├── analyzer/
├── assessment/
├── core/
├── discovery/
├── handshake/
├── reports/
├── samples/
├── simulator/
├── tests/
├── tools/
├── utils/
│
├── config.json
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
└── TEST_RESULTS.txt
```

## Requirements

- Python 3.10 or newer.
- Windows 10/11 or Linux.
- Git (only required for Git Clone installation).
- Windows: built-in WLAN service and a working Wi-Fi driver for discovery.
- Linux: NetworkManager `nmcli` for discovery. Install `network-manager` if appropriate for your distribution.
- Scapy for offline capture parsing.

**Important:** No Wi-Fi adapter is required for offline PCAP analysis or wireless simulation.

---

## Installation

### Method 1: Git Clone (Recommended)

First, install Git and Python if they are not already installed.

**Step 1 — Clone the repository**

```bash
git clone https://github.com/sachin-kale0/WIFORGE.git
```

**Step 2 — Open the project folder**

```bash
cd WIFORGE
```

### Windows PowerShell

**Step 3 — Create a virtual environment**

```powershell
py -3 -m venv .venv
```

**Step 4 — Activate the environment**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Step 5 — Install dependencies**

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**If PowerShell blocks activation**, use the virtual environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Linux / Kali Linux / Ubuntu

**Step 3 — Create a virtual environment**

```bash
python3 -m venv .venv
```

**Step 4 — Activate the environment**

```bash
source .venv/bin/activate
```

**Step 5 — Install dependencies**

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If virtual environment creation is unavailable on Debian-based systems:

```bash
sudo apt install python3-venv network-manager
```

---

## Method 2: Download ZIP

You can also install WIFORGE without Git.

1. Open the [WIFORGE GitHub Repository](https://github.com/sachin-kale0/WIFORGE).
2. Click the green **Code** button.
3. Select **Download ZIP**.
4. Extract the downloaded ZIP file.
5. Open a terminal inside the extracted `WIFORGE` folder.
6. Follow the Windows or Linux dependency installation instructions above.

[Download WIFORGE Source ZIP](https://github.com/sachin-kale0/WIFORGE/archive/refs/heads/main.zip)

---

## Run WIFORGE

Start the interactive terminal menu:

```bash
python main.py
```

### Available Commands

| Command | Description |
|---|---|
| `python main.py` | Launch interactive menu |
| `python main.py system` | Show OS and utility information |
| `python main.py discover` | Passive Wi-Fi discovery |
| `python main.py analyze samples/synthetic_demo.pcap` | Analyze sample PCAP |
| `python main.py simulate --scenario mixed` | Run wireless simulation |

### Supported Simulator Scenarios

- `basic`
- `mixed`
- `open`

Example:

```bash
python main.py simulate --scenario mixed
```

---

## Sample Capture

Regenerate the included synthetic Ethernet capture:

```bash
python tools/generate_sample_pcap.py
```

Analyze it:

```bash
python main.py analyze samples/synthetic_demo.pcap
```

**Note:** This sample intentionally does not contain 802.11 or EAPOL frames.

---

## Testing

Install pytest:

```bash
pip install pytest
```

Run the test suite:

```bash
python -m pytest -q
```

Tests use mock discovery output and synthetic data. They do not require a Wi-Fi adapter or root privileges.

---

## Reports

Use **menu option 07** to export the current session as:

- JSON
- TXT
- CSV

Discovery can also export its result directly using a filename ending in `.json`, `.txt`, or `.csv`.

---

## Troubleshooting

| Problem | Possible Solution |
|---|---|
| No discovery results | Check Wi-Fi, adapter, driver, and OS WLAN service or NetworkManager. |
| `netsh` unavailable | Run on Windows with WLAN support and check WLAN AutoConfig. |
| `nmcli` unavailable | Install or enable NetworkManager. |
| Permission denied | Check normal OS permissions required to view scan results. |
| Scapy missing | Activate the project environment and install `requirements.txt`. |
| Invalid capture | Verify that the file is a valid PCAP/PCAPNG file. |
| No EAPOL frames | The capture may not contain wireless EAPOL traffic. |

Avoid running unrelated commands as administrator or root.

---

## Safety and Scope

WIFORGE is intended for authorized defensive analysis and cybersecurity education.

- Discovery is passive and uses OS-provided scan results.
- Capture parsing is offline and read-only.
- Simulator output is synthetic.
- No real wireless signals are transmitted by the simulator.

The project intentionally excludes:

- Deauthentication attacks.
- Unauthorized packet injection.
- Credential theft.
- Wi-Fi password cracking.
- Unauthorized network access.

Use WIFORGE only on networks and data you own or are authorized to analyze.

---

## Known Limitations

- Windows `netsh` and Linux `nmcli` expose different fields. Channel, frequency, and security details depend on the OS and driver.
- Hidden SSIDs may appear with an empty name; BSSID visibility is OS-dependent.
- EAPOL frame counting is not a handshake-completeness verifier.
- Risk labels are conservative metadata observations, not a substitute for a full security audit.
- Hardware and driver combinations vary. Test live discovery on the target host.

---

## License

See the [LICENSE](LICENSE) file for license information.

---

## Author & Repository

**Project:** WIFORGE

**Repository:** https://github.com/sachin-kale0/WIFORGE

**Version:** 1.0

**WIFORGE — Understand. Analyze. Secure.**
