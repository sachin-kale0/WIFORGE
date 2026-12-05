from unittest.mock import patch
from discovery.windows import discover_windows
from discovery.linux import discover_linux

@patch("discovery.windows.run_command")
def test_windows_parser(mock):
    mock.return_value={"returncode":0,"stdout":"SSID 1 : TestNet\n    BSSID 1 : aa:bb:cc:dd:ee:ff\n        Signal : 75%\n        Channel : 6\n        Authentication : WPA2-Personal\n","stderr":""}
    result=discover_windows()
    assert result["networks"][0]["ssid"]=="TestNet"
    assert result["networks"][0]["channel"]==6

@patch("discovery.linux.run_command")
def test_linux_parser(mock):
    mock.return_value={"returncode":0,"stdout":"Lab:AA:BB:CC:DD:EE:FF:11:2412 MHz:80:WPA2\n","stderr":""}
    result=discover_linux()
    assert result["status"]=="ok"
    assert result["networks"][0]["ssid"]=="Lab"
