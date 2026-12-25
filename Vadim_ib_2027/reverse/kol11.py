s = 'cdc7ffc7f1d7e543c99fc541c949c94341fd9f43c79fedcbfd9f47e343414d4b534ddb'
s = bytes.fromhex(s)
s = list(s)
for byte in s:
    e1 = (byte >> 7 | byte << 1) % 256
    e2 = e1 ^ 0x42
    e3 = (e2 << 6 | e2 >> 2) % 256
    print(chr(e3), end='')