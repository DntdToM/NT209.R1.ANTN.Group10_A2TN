#!/usr/bin/env python3
import subprocess

with open("./basic-reverse", "rb") as f:
    data = f.read()

# Lấy chuỗi hard-coded password trong .rodata
marker = b"Your input hard-coded password: %s\n\x00"
start = data.find(marker) + len(marker)
end = data.find(b"\x00", start)
password = data[start:end].decode()

print(f"Password: {password}")

p = subprocess.Popen(["./basic-reverse"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
out, _ = p.communicate(f"1\n{password}\n")
print(out.strip())
