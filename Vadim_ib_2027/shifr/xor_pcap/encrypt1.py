key = open('key.bin', 'rb').read()
msg1 = open('message-1.bin', 'rb').read()
msg2 = open('message-2.bin', 'rb').read()
msg3 = open('message-3.bin', 'rb').read()
def encrypt(data: bytes, key: bytes) -> bytes:
    return bytes(
        byte ^ ((key[index % len(key)] + index) % 256)
        for index, byte in enumerate(data)
    )
print(encrypt(msg1, key).decode())
print(encrypt(msg2, key).decode())
print(encrypt(msg3, key).decode())
# vsosh{p4ck3ts_t3ll_th3_st0ry}