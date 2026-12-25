# for (local_24 = 0; sVar3 = strlen(param_1), (ulong)(long)local_24 < sVar3; local_24 = local_24 + 1
# ) {
# iVar2 = local_24;
# if (local_24 < 0) {
# iVar2 = local_24 + 3;
# }
# uVar4 = (int) * (char * )(param_3 + (iVar2 >> 2)) >>
# (('\x03' - (char)(local_24 % 4)) * '\x02' & 0x1fU);
# bVar1 = (byte)uVar4 & 3;
# if (bVar1 == 3) {
# local_26 = param_1[local_24] ^ 0xef;
# }
# else if (bVar1 < 4) {
# if (bVar1 == 2) {
# local_26 = param_1[local_24] ^ 0xbe;
# }
# else if (bVar1 < 3) {
# if ((uVar4 & 3) == 0) {
# local_26 = param_1[local_24] ^ 0xde;
# }
# else if (bVar1 == 1) {
# local_26 = param_1[local_24] ^ 0xad;
# }
# }
# }
# * (byte * )(local_24 + param_2) = local_26;
# }
# return;
s = 'dbad80cdc5c5e39ed89d99c1f2abed8ac9dced9ecbe1adac99efd0b09cd09ac8df898aceed92'
s = bytes.fromhex(s)
key = b'NeuralKey123'
# uVar4 = (int) * (char * )(param_3 + (iVar2 >> 2)) >>
# (('\x03' - (char)(local_24 % 4)) * '\x02' & 0x1fU);
for i in range(len(s)):
    v4 = key[i >> 2]  >> (ord('\x03') - (i % 4)) * ord('\x02') & 0x1f
    v4 = v4 & 3
    if v4 == 3:
        print(chr(s[i] ^ 0xef), end='')
    if v4 == 2:
        print(chr(s[i] ^ 0xbe), end='')
    if v4 == 0:
        print(chr(s[i] ^ 0xde), end='')
    if v4 == 1:
        print(chr(s[i] ^ 0xad), end='')