alf = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_.'
flag = 'frIIyf3z5nB8jnbc3Nnq0eD99n9c22w99TcInXBPbCT'
t2 = 'urSfHw3ME1ik.XTRns_oGBFCQIh5Ugbje4YdNZ8WyLqPpKzJaD-6cOV2xvm97A0lt'
t1 = '.HU_PnCs6YJzMijaAL1S2t4Ipleq3yoOKku8DZ9WBghw7G0bRE-5fdVFxrTXNvcQm'

def decrypt(text, t):
    s = ''
    for x in range(len(text)):
        s += alf[t.index(text[x])]
    return s
dec = decrypt(flag, t2)
dec = decrypt(dec, t1)
print(dec)