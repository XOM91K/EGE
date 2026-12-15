b = '7268605a615caab222afa2143b96f3a4b0154f4138a05c1297b2079291f0b6f1653c45abaaa517354eab'
b = list(bytes.fromhex(b))
key = b'ELF'
print(b)
i = 0
while i + 2 < len(b):
    v1 = b[i + 1]
    v2 = b[i + 2]
    v7 = (key[1] ^ v1) + (key[0] ^ b[i])
    v3 = key[1]
    v4 = key[2]
    v5 = key[2]
    v6 = key[0]
    print(chr(v7))
    print(chr((v4 ^ v2) + (v3 ^ v1)))
    print(chr((v6 ^ v7) + (v5 ^ v2)))
    i += 3
