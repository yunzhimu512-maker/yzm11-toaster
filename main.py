#!/usr/bin/env python3
import sys

ENTRY = "You bought an air fryer, moved me to the garage shelf, and still expect me to brown your bagels like nothing happened."

def main():
    with open("./output.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0

if __name__ == "__main__":
    sys.exit(main())
