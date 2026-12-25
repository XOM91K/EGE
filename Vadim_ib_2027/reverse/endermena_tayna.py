enc = [0x71, 0x2c, 0x26, 0x71, 0x30, 0x1d]
for i in range(len(enc)):
    enc[i] = enc[i] ^ 0x42
print(bytes(enc))
encoded = b"pu40f"
secret = [0, 0, 0, 0, 0]
for i in range(len(encoded)):
    if (encoded[i] >= ord('a') and encoded[i] <= ord('z')):
        secret[i] = ((encoded[i] - ord('a') + 13) % 26) + ord('a');
    elif (encoded[i] >= ord('A') and encoded[i] <= ord('Z')):
        secret[i] = ((encoded[i] - ord('A') + 13) % 26) + ord('A');
    else:
        secret[i] = encoded[i]
print(bytes(secret))
shifted = [0x62, 0x70, 0x37, 0x76, 0x77, 0x36, 0x75, 0x80]
for i in range(len(shifted)):
    shifted[i] = shifted[i] - 3
print(bytes(shifted))