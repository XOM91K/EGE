import struct
# s = '47415c5c475d4d5c783036404a4d4c69575c7830335d505c783034586e5a5c78303746515c7830354340414648'
s = b'GA\\G]M\x06@JMLiW\x03]P\x04XnZ\x07FQ\x05C@AFH'
d = bytearray(s)

#0x5a5d4757 0x26e4f45575e575c 0x7475b4341470745   7 0xd 0x15
c1 = struct.pack('<I', 0x5a5d4757)
c2 = struct.pack('<Q', 0x26e4f45575e575c)
c3 = struct.pack('<Q', 0x7475b4341470745)
d[6:10] = c1
d[12:20] = c2
d[20:28] = c3
s = d
# s = c1 + c2 + c3
# print(s)

# 7 13 21
# vsosh{7yyyy_f1nd1n_h4rd3rrrr}
# vsosh{7funn_f1nd1n_h4rd3rrrr}
# vsosh{7funnyyy_f1nd1n_h4rd3rrrr}
# funn iaoev{[4 t5tuvmv5
key = b'123456'
for x in range(len(s)):
    print(chr(s[x] ^ key[x % 6]), end='')
