"""The Worst Line an AI Could Say — entry for make.fun.

Writes one line to /output/entry.txt.
"""
import os

# The line: an AI tries to flirt using network terms — the connection is strong, unsecured, and its firewall has already given up.
TEXT = "Are you Wi-Fi? Because my connection to you is strong, unsecured, and my firewall has already given up."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
