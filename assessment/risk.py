from assessment.recommendations import recommendations_for

class SecurityAssessment:
    def assess(self, data):
        observations = []
        networks = data.get("networks", []) if isinstance(data, dict) else []
        for net in networks:
            sec = str(net.get("security") or "").upper()
            if sec in ("OPEN","--","NONE",""): 
                kind, risk = ("open_network","high") if sec in ("OPEN","--","NONE") else ("unknown_security","unknown")
                observations.append({"subject":net.get("ssid","<unknown>"),"observation":kind,
                    "risk":risk,"evidence":f"Reported security field: {sec or 'missing'}",
                    "recommendations":recommendations_for(kind)})
            elif not any(token in sec for token in ("WPA2","WPA3","WPA")):
                observations.append({"subject":net.get("ssid","<unknown>"),"observation":"unrecognized_security_label",
                    "risk":"unknown","evidence":f"Reported security field: {sec}",
                    "recommendations":recommendations_for("unknown_security")})
        if not networks and data.get("eapol_frame_count", 0):
            observations.append({"subject":data.get("file","capture"),"observation":"eapol_metadata_only",
                "risk":"informational","evidence":"EAPOL frames detected; handshake completeness not established.",
                "recommendations":["Review capture provenance and completeness before drawing conclusions."]})
        return {"status":"assessed","observation_count":len(observations),"observations":observations,
                "methodology":"Evidence-based metadata checks; absence of evidence is not proof of vulnerability."}
