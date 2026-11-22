#!/usr/bin/env python3
import subprocess

# Username của nhóm được tạo ở trên
user = "260110042"

arr33 = [ord(user[2]), ord(user[3]), ord(user[7]), ord(user[8])] + [0x30, 0x72, 0x64, 0x63, 0x4F]
sorted_user = sorted(ord(c) for c in user)
pwd = "".join(chr((sorted_user[i] + arr33[i]) // 2) for i in range(9))

print(f"User: {user} | Pass: {pwd}")

p = subprocess.Popen(["./basic-reverse"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
out, _ = p.communicate(f"3\n{user}\n{pwd}\n")
print(out.strip())
