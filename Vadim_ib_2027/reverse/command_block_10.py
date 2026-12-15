flag = b'\x00\x0e\x00K\x00H\x0c\x00\r\x00WFYLF,\x0c@\x04N0M7P\x19\x00J/TAOZ\x0f'
flag = list(flag)
key = b'vsosh{k3y_g3n3r8d}'
# for (i = 0; i < len; i = i + 1) {
# if ((i & 1) == 0) {
# output[i] = xor_key[i % 0x12] ^ input[i];
# }
# else {
# output[i] = xor_key[(0x12 - i % 0x12) % 0x12] ^ input[i];
# }
# }
for x in range(len(flag)):
    if x % 2 == 0:
        print(chr(flag[x] ^ key[x % len(key)]), end='')
    else:
        print(chr(flag[x] ^ key[(0x12 - x % 0x12) % 0x12]), end='')