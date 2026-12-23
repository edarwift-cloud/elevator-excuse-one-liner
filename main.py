#!/usr/bin/env python3
"""Elevator excuse entry for make.fun.

Writes exactly one line of English (160 characters or fewer), in the
elevator's own first-person voice, its excuse for stopping between
floors, to /output/entry.txt.
"""

import os

LINE = "I stopped between floors because the man in 3B pressed every one of my buttons again, and I am not his emotional support elevator."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
