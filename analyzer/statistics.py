from collections import Counter
def summarize_packets(records):
    protocols, frame_types = Counter(), Counter()
    for item in records:
        for layer in item.get("layers", []): protocols[layer] += 1
        if item.get("dot11_type") is not None:
            frame_types[str(item["dot11_type"])] += 1
    return {"protocol_counts":dict(protocols),"dot11_frame_type_counts":dict(frame_types),
            "packet_count":len(records)}
