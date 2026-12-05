class HandshakeMetadataAnalyzer:
    """Reports EAPOL presence only; does not recover or test credentials."""
    def inspect(self, analysis):
        if not analysis:
            return {"status":"no_input","message":"Analyze a PCAP file first."}
        count = int(analysis.get("eapol_frame_count", 0) or 0)
        return {"status":"inspected","eapol_frame_count":count,
            "eapol_present":count > 0,
            "metadata_observation":"EAPOL frames are present in this capture." if count else "No EAPOL frames were identified.",
            "completeness":"Not established",
            "limitations":["EAPOL presence does not prove a complete WPA handshake.",
            "Frame sequence, retransmissions, capture loss and context affect interpretation.",
            "No password cracking or credential recovery is performed."]}
