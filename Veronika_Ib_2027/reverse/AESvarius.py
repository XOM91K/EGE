s = open('flag_enc', 'rb').read()
key = s[:256]
image = s[256:]
r = []
for x in range(len(image)):
    r.append((image[x] ^ key[x % len(key)]))
r = bytes(r)
d = open('flag_dec.png', 'wb')
d.write(r)