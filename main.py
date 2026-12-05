"""WIFORGE command-line entry point."""
import argparse
import json
from pathlib import Path
from core.engine import WiforgeEngine
from core.platform import system_info
from utils.formatting import banner, print_error, print_ok, print_info

def interactive(engine):
    print(banner())
    actions = {
        "1": ("Wi-Fi Discovery", lambda: discover(engine)),
        "2": ("Network Information", lambda: show_system()),
        "3": ("Offline PCAP Analyzer", lambda: analyze(engine)),
        "4": ("Handshake Metadata Analyzer", lambda: handshake(engine)),
        "5": ("Wi-Fi Simulator", lambda: simulate(engine)),
        "6": ("Security Assessment", lambda: assess(engine)),
        "7": ("Report Generator", lambda: report(engine)),
        "8": ("System Information", show_system),
    }
    while True:
        print("\n[01] Wi-Fi Discovery       [02] Network Information")
        print("[03] Offline PCAP Analyzer [04] Handshake Metadata")
        print("[05] Wi-Fi Simulator      [06] Security Assessment")
        print("[07] Report Generator     [08] System Information")
        print("[00] Exit")
        choice = input("\nWIFORGE >> ").strip()
        if choice == "0" or choice == "00":
            print("WIFORGE closed.")
            return
        item = actions.get(choice)
        if not item:
            print_error("Choose a listed option.")
            continue
        try:
            item[1]()
        except (KeyboardInterrupt, EOFError):
            print("\nOperation cancelled.")
        except Exception as exc:
            print_error(f"{type(exc).__name__}: {exc}")

def discover(engine):
    result = engine.discovery.discover()
    print(json.dumps(result, indent=2))
    if result.get("networks"):
        path = input("Export path (blank to skip): ").strip()
        if path:
            engine.reports.export(result, path)
            print_ok(f"Exported to {path}")

def analyze(engine):
    path = input("PCAP/PCAPNG path: ").strip().strip('"')
    result = engine.analyzer.analyze(path)
    print(json.dumps(result, indent=2))
    engine.last_analysis = result

def handshake(engine):
    result = engine.handshake.inspect(engine.last_analysis)
    print(json.dumps(result, indent=2))

def simulate(engine):
    name = input("Scenario [basic/mixed/open] (basic): ").strip() or "basic"
    result = engine.simulator.run(name)
    print(json.dumps(result, indent=2))
    engine.last_simulation = result

def assess(engine):
    source = engine.last_analysis or engine.last_simulation or {}
    result = engine.assessment.assess(source)
    print(json.dumps(result, indent=2))
    engine.last_assessment = result

def report(engine):
    data = {"discovery": engine.last_discovery, "analysis": engine.last_analysis,
            "simulation": engine.last_simulation, "assessment": engine.last_assessment}
    fmt = input("Format [json/txt/csv]: ").strip().lower()
    path = input("Output path: ").strip().strip('"')
    engine.reports.write(data, path, fmt or "json")
    print_ok(f"Report written: {path}")

def show_system():
    print(json.dumps(system_info(), indent=2))

def main():
    parser = argparse.ArgumentParser(description="WIFORGE Wireless Security Analysis Framework")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("system")
    sub.add_parser("discover")
    a = sub.add_parser("analyze"); a.add_argument("pcap")
    s = sub.add_parser("simulate"); s.add_argument("--scenario", default="basic")
    args = parser.parse_args()
    engine = WiforgeEngine()
    if args.command == "system":
        show_system()
    elif args.command == "discover":
        print(json.dumps(engine.discovery.discover(), indent=2))
    elif args.command == "analyze":
        print(json.dumps(engine.analyzer.analyze(args.pcap), indent=2))
    elif args.command == "simulate":
        print(json.dumps(engine.simulator.run(args.scenario), indent=2))
    else:
        interactive(engine)

if __name__ == "__main__":
    main()
