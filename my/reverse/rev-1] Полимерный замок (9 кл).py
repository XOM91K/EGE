b = 'dbad80cdc5c5e39ed89d99c1f2abed8ac9dced9ecbe1adac99efd0b09cd09ac8df898aceed92'
b = bytes.fromhex(b)
b = list(b)
key = 'NeuralKey123'
print(b)
print(key)
for i in range(len(b)):
    v = (ord((key[i >> 2])) >> ((ord('\x03') - (i % 4)) * ord('\x02') & 0x1f)) & 3
    #   }
    if v == 3:
        print(chr(b[i] ^ 0xef))
    elif v == 2:
        print(chr(b[i] ^ 0xbe))
    elif v == 1:
        print(chr(b[i] ^ 0xad))
    else:
        print(chr(b[i] ^ 0xde))
