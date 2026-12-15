# for (i = 0; ln = strlen(param_1), (ulong)(long)i < ln; i = i + 1) {
# ii = i;
# if (i < 0) {
# ii = i + 3;
# }
# uVar2 = (int) * (char * )(param_3 + (ii >> 2)) >> (('\x03' - (char)(i % 4)) * '\x02' & 0x1fU);
# bVar1 = (byte)uVar2 & 3;
# if (bVar1 == 3) {
# local_26 = param_1[i] ^ 0xef;
# }
# else if (bVar1 < 4) {
# if (bVar1 == 2) {
# local_26 = param_1[i] ^ 0xbe;
# }
# else if (bVar1 < 3) {
# if ((uVar2 & 3) == 0) {
# local_26 = param_1[i] ^ 0xde;
# }
# else if (bVar1 == 1) {
# local_26 = param_1[i] ^ 0xad;
# }
# }
# }
# * (byte * )(i + param_2) = local_26;
# }
# return;
key = 'NeuralKey123'
flag = list(bytes.fromhex('dbad80cdc5c5e39ed89d99c1f2abed8ac9dced9ecbe1adac99efd0b09cd09ac8df898aceed92'))
print(flag)
print(key)
# (int) * (char * )(param_3 + (ii >> 2)) >> (('\x03' - (char)(i % 4)) * '\x02' & 0x1fU);
for i in range(len(flag)):
    v2 = ord(key[i >> 2]) >> (ord('\x03') - ord(chr(i % 4))) * ord('\x02') & 0x1f
    v2 = v2 & 3
    if v2 == 3:
        print(chr(flag[i] ^ 0xef),end='')
    elif v2 == 2:
        print(chr(flag[i] ^ 0xbe), end='')
    elif v2 == 0:
        print(chr(flag[i] ^ 0xde), end='')
    elif v2 == 1:
        print(chr(flag[i] ^ 0xad), end='')