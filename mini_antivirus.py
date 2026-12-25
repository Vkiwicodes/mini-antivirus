import hashlib
import os
from datetime import datetime


def risky_name(name):
    low = name.lower()
    if low.endswith((".exe", ".bat", ".scr", ".vbs")):
        print("Risky file type:", name)
        if low.count(".") > 1:
            print("Double extension, possible disguise!")


def scan_folder():
    folder = input("Folder path: ")
    if not os.path.isdir(folder):
        print("Folder not found.")
        return
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            print("\nChecking", name)
            risky_name(name)
            scan_file(path)


saved = {}


def check_change():
    name = input("File name: ")
    try:
        with open(name, "rb") as f:
            mark = hashlib.sha256(f.read()).hexdigest()
    except OSError:
        print("Cannot open file.")
        return
    if name not in saved:
        print("Fingerprint saved. Check again later.")
    elif saved[name] == mark:
        print("File is unchanged.")
    else:
        print("Warning: file has changed!")
    saved[name] = mark


def check_password():
    word = input("Test password (not a real one): ")
    score = sum([
        len(word) >= 12,
        any(c.isupper() for c in word),
        any(c.isdigit() for c in word),
        any(not c.isalnum() for c in word),
    ])
    print("Strength:", score, "out of 4")


def report(text):
    print(text)
    with open("scan_report.txt", "a") as f:
        f.write(f"{datetime.now():%d-%m-%Y %H:%M} {text}\n")


def scan_file(name=None):
    if name is None:
        name = input("File name: ")
        risky_name(name)
    try:
        with open(name, errors="ignore") as f:
            found = False
            for number, line in enumerate(f, start=1):
                if "virus" in line.lower() or "hack" in line.lower():
                    report(f"{name}: threat on line {number}")
                    found = True
        if not found:
            report(f"{name}: no bad words found")
    except OSError:
        print("Cannot open file.")


def check_link():
    url = input("Paste link: ").strip().lower()
    score = 0

    if url.startswith("http://"):
        score += 1
    if "@" in url:
        score += 1
    if "verify" in url or "free-gift" in url:
        score += 1

    if score == 0:
        print("No warning signs found.")
    elif score == 1:
        print("Be careful.")
    else:
        print("Suspicious!")


actions = {"1": scan_file, "2": check_link, "3": scan_folder,
           "4": check_change, "5": check_password}

while True:
    print("\n1. Scan file\n2. Check link\n3. Scan folder")
    print("4. File change check\n5. Password check\n6. Exit")
    choice = input("Choice: ")
    if choice == "6":
        break
    elif choice in actions:
        actions[choice]()
    else:
        print("Pick 1 to 6.")
