# i = 0;
# while (true) {
# len = strlen(param_1);
# if (len <= i)
# break;
# bVar1 = param_1[i + 1];
# bVar2 = param_1[i + 2];
# bVar7 = (param_3[1] ^ bVar1) + (*param_3 ^ param_1[i]);
# bVar3 = param_3[1];
# bVar4 = param_3[2];
# bVar5 = param_3[2];
# bVar6 = *param_3;
# *(byte *)(param_2 + i) = bVar7;
# *(byte *)(i + 1 + param_2) = (bVar4 ^ bVar2) + (bVar3 ^ bVar1);
# *(byte *)(i + 2 + param_2) = (bVar6 ^ bVar7) + (bVar5 ^ bVar2);
# i = i + 3;
# }
# return;
o = list(bytes.fromhex('7268605a615caab222afa2143b96f3a4b0154f4138a05c1297b2079291f0b6f1653c45abaaa517354eab'))
print(o)
x = [0] * len(o)
key = b'ELF'
i = 0
while i + 3 <= len(o):
    k1 = key[1]
    k2 = key[2]
    k0 = key[0]
    # o[i] = (k1 ^ x1) + (k0 ^ x0)
    # o[i + 1] = (k2 ^ x2) + (k1 ^ x1)
    # o[i + 2] = (k0 ^ o[i]) + (k2 ^ x2)
    #
    # o[i] = (k1 ^ x1) + (k0 ^ x0)
    x2 = ((o[i + 2] - (k0 ^ o[i])) & 0xFF) ^ k2
    x1 = ((o[i + 1] - (k2 ^ x2)) & 0xFF) ^ k1
    x0 = ((o[i] - (k1 ^ x1)) & 0xFF) ^ k0
    x[i] = x0
    x[i + 1] = x1
    x[i + 2] = x2
    i += 3
print(bytes(x).decode())

