key = open('flag_enc', 'rb').read()[:16]
print(key)
f = open('flag_enc', 'rb').read()[256:]
for x in range(len(f)):
    print(chr(f[x] ^ key[x % 16]), end='')