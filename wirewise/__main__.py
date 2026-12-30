"""Menu. Run from the project folder:  python3 -m wirewise"""
from .config import load_wiring
from .history import save
from .report import ai_prompt, report
from .rules import diagnose
from .simulator import SCENARIOS, readings

QUESTIONS = ["Left motor setting (%)", "Right motor setting (%)",
             "Left wheel turns in 10 s", "Right wheel turns in 10 s",
             "Changed recently"]

def main():
    wiring = load_wiring()
    last = None
    while True:
        print()
        for i, scenario in enumerate(SCENARIOS, 1):
            print(f"{i}. {scenario[0]}")
        choice = input("Number, f = record fix for last case, q = quit: ").strip()
        if choice == "q":
            return
        if choice == "f":
            if last is None:
                print("Run a case first.")
                continue
            save({"fix_for": last, "cause": input("Actual cause: "),
                  "fix": input("What fixed it: ")})
            print("Saved.")
            continue
        if not (choice.isdigit() and 1 <= int(choice) <= len(SCENARIOS)):
            continue
        title, problem, changes, _ = SCENARIOS[int(choice) - 1]
        data = readings(wiring, changes)
        print("Answer if you know, or just press Enter.")
        notes = {q: input(f"  {q}: ").strip() for q in QUESTIONS}
        text = report(wiring, problem, data, notes)
        print("\n" + text)
        with open("ai_report.txt", "w", encoding="utf-8") as f:
            f.write(ai_prompt(text))
        status = {p: s for p, (s, _) in diagnose(wiring, data).items()}
        save({"case": title, "simulated": True, "readings": data,
              "status": status, "notes": notes})
        last = title
        print("\nSaved ai_report.txt and added the case to history.jsonl")

if __name__ == "__main__":
    main()
