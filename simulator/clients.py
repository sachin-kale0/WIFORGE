def make_clients(count=3):
    return [{"client_id":f"SIM-CLIENT-{i+1:02d}","signal_percent":max(20,90-i*12),
             "state":"associated"} for i in range(count)]
