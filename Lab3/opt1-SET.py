#!/usr/bin/env python3
import subprocess
import re

with open("./basic-reverse", "rb") as f:
    candidates = set(re.findall(rb"[\x20-\x7e]{6,}", f.read()))

for cand in candidates:
    s = cand.decode("latin-1")
    print(f"Testing: {s}")
    p = subprocess.Popen(["./basic-reverse"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    out, _ = p.communicate(f"1\n{s}\n")
    if "Congrats!" in out and "Nice try" not in out:
        print(f"\nFound: {s}")
        print(out.strip())
        break
