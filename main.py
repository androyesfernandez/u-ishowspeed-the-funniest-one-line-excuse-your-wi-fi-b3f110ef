#!/usr/bin/env python3
"""The funniest one-line excuse my Wi-Fi ever gave for dropping.

The joke: every home network has that one haunted printer. It showed up
years ago, broadcast its distress to the whole street, refused every
attempt to remove it, and outlived every router since. In the end the
Wi-Fi did not crash at all -- it simply went into hiding to escape it.
The excuse pins the outage on one very specific, very relatable
houseguest, and lands on the router confessing that it ran away.
"""

import os

EXCUSE = (
    "Your printer joined my network in 2019 screaming for help "
    "and never left. I finally hid."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
