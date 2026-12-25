# import codecs
# s = '5a5d475726e4f45575e575c7475b4341470745'
# s = codecs.escape_decode(bytes.fromhex(s))[0]
# print(s)
# key = b'123456'
# for x in range(len(s)):
#     print(chr(s[x] ^ key[x % 6]), end='')
import struct
#0x5a5d47570x26e4f45575e575c0x7475b4341470745
    # *(undefined4 *)((long)param_1 + 7) = 0x5a5d4757;
    # *(undefined8 *)((long)param_1 + 0xd) = 0x26e4f45575e575c;
    # *(undefined8 *)((long)param_1 + 0x15) = 0x7475b4341470745;
a = struct.pack('<I', 0x5a5d4757)
b = struct.pack('<Q', 0x26e4f45575e575c)
c = struct.pack('<Q', 0x7475b4341470745)
s = a + b + c
key = b'123456'
for x in range(len(s)):
    print(chr(s[x] ^ key[x % 6]), end='')