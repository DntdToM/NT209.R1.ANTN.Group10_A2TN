#!/usr/bin/env python3
import subprocess

n1 = ord('n') & 0x0F
n2 = (0 + n1) ** 2
n3 = sum(1 for i in range(min(n1, n2), max(n1, n2) + 1) if i % 6 == 0)

ans = f"{n1} {n2} {n3}"
print(f"Input: {ans}")

p = subprocess.Popen(["./basic-reverse"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
out, _ = p.communicate(f"2\n{ans}\n")
print(out.strip())
