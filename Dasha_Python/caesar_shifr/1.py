alf = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.lower()
flag = 'zwswl{v0x4_f85_r3yv4p_tv0x0g0p_3}'
for x in flag:
    if x in alf:
        print(alf[alf.index(x) - 4], end='')
    else:
        print(x, end='')