def packet_summary(packet):
    layers = []
    try:
        layer = packet
        while layer:
            layers.append(layer.__class__.__name__)
            layer = layer.payload
            if layer.__class__.__name__ == "NoPayload": break
    except Exception:
        pass
    return {"layers":layers,"length":len(packet)}
