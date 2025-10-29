import random, time

def simulate_5g_transmission(packet):
    """Simulate latency and possible packet loss"""
    latency = random.uniform(1, 10)  # milliseconds
    packet_loss = random.random() < 0.02  # 2% chance of loss

    time.sleep(latency / 1000)  # simulate delay

    if packet_loss:
        print("⚠ Packet lost during transmission!")
        return None
    else:
        packet["5G_latency_ms"] = round(latency, 2)
        return packet
