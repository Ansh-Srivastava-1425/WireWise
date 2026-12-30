"""Builds the text report and the AI prompt."""
from .rules import diagnose

def report(wiring, problem, data, notes=None):
    lines = ["=== WireWise report (SIMULATED readings) ===", f"Problem seen: {problem}"]
    for port, (status, hint) in diagnose(wiring, data).items():
        part = wiring[port]
        line = (f"Port {port} {part['name']:<13}{status:<14}"
                f"{data[port]['ma']} mA (normal {part['normal_ma']})")
        lines.append(line + (f" -> check {hint}" if hint else ""))
    for label, value in (notes or {}).items():
        lines.append(f"{label}: {value or 'not measured'}")
    return "\n".join(lines)

def ai_prompt(text):
    return ("You help diagnose a two-wheel robot. Use only the facts below.\n"
            "Give the most likely cause and one safe check to do next.\n"
            "If the facts are not enough, say what to measure.\n\n" + text)
