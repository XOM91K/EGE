#bytes.fromhex('cdc7ffc7f1d7e543c99fc541c949c94341fd9f43c79fedcbfd9f47e343414d4b534ddb')
flag = b'\xcd\xc7\xff\xc7\xf1\xd7\xe5C\xc9\x9f\xc5A\xc9I\xc9CA\xfd\x9fC\xc7\x9f\xed\xcb\xfd\x9fG\xe3CAMKSM\xdb'
flag = list(flag)
for x in range(len(flag)):
    #return (uint)param_1 << 7 | (uint)(param_1 >> 1)
    #return param_1 ^ 0x42;
    #return (uint)(param_1 >> 6) | (uint)param_1 << 2;
    d = ((flag[x] >> 7) | (flag[x] << 1)) & 0xFF
    d = d ^ 0x42
    d = ((d << 6) | (d >> 2)) & 0xFF
    print(chr(d), end='')