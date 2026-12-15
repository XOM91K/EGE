# ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_.
flag = 'frIIyf3z5nB8jnbc3Nnq0eD99n9c22w99TcInXBPbCT'
t1 = 'urSfHw3ME1ik.XTRns_oGBFCQIh5Ugbje4YdNZ8WyLqPpKzJaD-6cOV2xvm97A0lt'
t2 = '.HU_PnCs6YJzMijaAL1S2t4Ipleq3yoOKku8DZ9WBghw7G0bRE-5fdVFxrTXNvcQm'

def decrypt(flag, t):
    s = ''
    alf = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_.'
    for i in range(len(flag)):
        s += alf[t.index(flag[i])]
    return s
print(decrypt(decrypt(flag, t1), t2))