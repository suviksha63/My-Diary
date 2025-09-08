"""
MyDiary - A super simple console diary app.
Features:
1) Add a new diary entry (stored with timestamp)
2) View all entries
3) Exit

Run:
    python diary.py
"""
import sys
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).with_name("diary.txt")

def add_entry():
    print("\nType your diary entry. Press Enter to save.")
    text = input("> ").strip()
    if not text:
        print("No text entered. Entry not saved.")
        return
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(DATA_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {text}\n")
    print("✅ Saved!")

def view_entries():
    if not DATA_FILE.exists():
        print("\nNo entries yet. Start by adding one!")
        return
    print("\n--- Your Diary ---")
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        for line in f:
            print(line.rstrip())
    print("--- End ---\n")

def menu():
    while True:
        print("")
        print("📝 MyDiary")
        print("1) Add Entry")
        print("2) View Entries")
        print("3) Exit")
        choice = input("Enter choice (1-3): ").strip()
        if choice == "1":
            add_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            print("Bye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\nInterrupted. Bye!")
        sys.exit(0)