# i = 0;
# while (true) {
# sVar8 = strlen(param_1);
# if (sVar8 <= i)
# break;
# bVar1 = param_1[i + 1];
# bVar2 = param_1[i + 2];
# bVar7 = (param_3[1] ^ bVar1) + (*param_3 ^ param_1[i]);
# bVar3 = param_3[1];
# bv4 = param_3[2];
# bVar6 = *param_3;
# *(byte *)(param_2 + i) = bVar7;
# *(byte *)(i + 1 + param_2) = (bv4 ^ bVar2) + (bVar3 ^ bVar1);
# *(byte *)(i + 2 + param_2) = (bVar6 ^ bVar7) + (bv4 ^ bVar2);
# i = i + 3;
# }
# return;
o = list(bytes.fromhex('7268605a615caab222afa2143b96f3a4b0154f4138a05c1297b2079291f0b6f1653c45abaaa517354eab'))
key = 'ELF'
x = []
for i in range(0, len(o), 3):
    k0 = ord(key[0])
    k1 = ord(key[1])
    k2 = ord(key[2])
    o0 = o[i]
    o1 = o[i + 1]
    o2 = o[i + 2]
    x2 = ((o2 - (k0 ^ o0)) % 256) ^ k2
    x1 = ((o1 - (k2 ^ x2)) % 256) ^ k1
    x0 = ((o0 - (k1 ^ x1)) % 256) ^ k0
    x.extend([x0, x1, x2])
print(bytes(x))