from pathlib import Path
import sys
key = open('key.bin', 'rb').read()
msg = open('message-1.bin', 'rb').read()
msg2 = open('message-2.bin', 'rb').read()
msg3 = open('message-3.bin', 'rb').read()
def encrypt(data: bytes, key: bytes) -> bytes:
    return bytes(
        byte ^ ((key[index % len(key)] + index) % 256)
        for index, byte in enumerate(data)
    )
print(encrypt(msg, key))
print(encrypt(msg2, key))
print(encrypt(msg3, key))
