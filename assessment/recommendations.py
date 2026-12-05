def recommendations_for(observation):
    if observation == "open_network":
        return ["Avoid transmitting sensitive information over an open WLAN.",
                "Use a trusted VPN when appropriate; prefer WPA2-AES or WPA3 for networks you administer."]
    if observation == "unknown_security":
        return ["Verify the access point configuration through an authorized administrator.",
                "Do not infer vulnerability from missing capture metadata."]
    return ["Use WPA3-Personal or WPA2-AES where compatible.",
            "Disable WPS if it is not required and keep access point firmware updated."]
