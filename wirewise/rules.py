"""Fault rules. No hardware or AI code belongs here."""

def check(part, r):
    """Return (status, what to check) for one port."""
    normal = part["normal_ma"]
    if r["ma"] > 2 * normal:
        return "HIGH CURRENT", "switch off; look for a short or a jammed part"
    if r["ma"] < 0.1 * normal:
        if part["type"] == "motor":
            return "OPEN CIRCUIT", "motor cable, motor and driver"
        if not r["replies"]:
            return "DISCONNECTED", "plug, then power and ground wires"
        return "ODD READING", "current sensor"
    if part["type"] == "sensor" and not r["replies"]:
        return "NO REPLY", "SDA and SCL wires, then the sensor"
    return "OK", ""

def diagnose(wiring, data):
    return {port: check(part, data[port]) for port, part in wiring.items()}
