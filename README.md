# WireWise

A robot wiring checker that reports faults in text that people and AI can understand.

## Status
- [x] Fault rules and report, tested on simulated readings
- [ ] Detect one unplugged sensor on real hardware
- [ ] Four ports with current sensing
- [ ] Live ESP32 readings in the Python program
- [ ] Circuit board

## Run (Python 3, no extra packages)
From this folder:

    python3 -m wirewise
    python3 -m unittest

## Folders
| Folder | Contents |
|---|---|
| wirewise/ | Python program |
| config/ | Wiring map (edit this to match your robot) |
| tests/ | Automatic checks |
| firmware/ | ESP32 sketches |
| hardware/ | Wiring tables |
| docs/ | Requirements and project log |
