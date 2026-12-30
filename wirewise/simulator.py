"""Made-up readings that stand in for the ESP32."""

# title, problem seen on the robot, changes from healthy, expected faults
SCENARIOS = [
    ("Everything healthy", "none", {}, {}),
    ("Right sensor unplugged", "robot hits things on the right",
     {2: {"ma": 0, "replies": False}}, {2: "DISCONNECTED"}),
    ("Broken signal wire", "left sensor gives no data",
     {1: {"replies": False}}, {1: "NO REPLY"}),
    ("Short circuit", "controller keeps restarting",
     {2: {"ma": 450, "replies": False}}, {2: "HIGH CURRENT"}),
    ("Right motor wire off", "robot turns in circles",
     {4: {"ma": 2}}, {4: "OPEN CIRCUIT"}),
    ("Left wheel jammed", "robot barely moves",
     {3: {"ma": 700}}, {3: "HIGH CURRENT"}),
    ("Puzzle: drifts left", "robot drifts left",
     {3: {"ma": 150}, 4: {"ma": 260}}, {}),
]

def readings(wiring, changes):
    data = {p: {"ma": part["normal_ma"], "replies": True} for p, part in wiring.items()}
    for port, change in changes.items():
        data[port].update(change)
    return data
