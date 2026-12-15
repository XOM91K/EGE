def qfilztck(aeqhynql, aizjphrp):
    avjsntow = []
    for axhedaur in aeqhynql:
        if axhedaur.isascii() and axhedaur.isalpha():
            bkjpgoke = ord("A") if axhedaur.isupper() else ord("a")
            btcrnvob = (ord(axhedaur) - bkjpgoke + aizjphrp) % 26
            avjsntow.append(chr(bkjpgoke + btcrnvob))
        else:
            avjsntow.append(axhedaur)
    return "".join(avjsntow)


def vrenytsw(bykwzfpr):
    return bykwzfpr[::-1]


def ibowfrtd(chwytpwh):
    cykvsonw = list(chwytpwh)
    daoljsxk = 0
    while daoljsxk + 1 < len(cykvsonw):
        cykvsonw[daoljsxk], cykvsonw[daoljsxk + 1] = (
            cykvsonw[daoljsxk + 1],
            cykvsonw[daoljsxk],
        )
        daoljsxk = daoljsxk + 2
    return "".join(cykvsonw)
# 
def naggtfei(dfjgiasm):
    dwnjdkdz = []
    for eaplhuqq in dfjgiasm:
        if eaplhuqq.isascii() and eaplhuqq.isalpha():
            etocdfyj = ord("A") if eaplhuqq.isupper() else ord("a")
            fkbmyyrd = ord(eaplhuqq) - etocdfyj
            dwnjdkdz.append(chr(etocdfyj + (25 - fkbmyyrd)))
        else:
            dwnjdkdz.append(eaplhuqq)
    return "".join(dwnjdkdz)


def plofhkvj(flqmahbp, fugszvqb):
    if len(flqmahbp) == 0:
        return flqmahbp
    fuqzrvfj = fugszvqb % len(flqmahbp)
    return flqmahbp[fuqzrvfj:] + flqmahbp[:fuqzrvfj]


def syxajdbg(gbbgmzhg):
    gbmseagy = len(gbbgmzhg) // 2
    gewaoedm = len(gbbgmzhg) % 2
    groqhgzv = gbbgmzhg[:gbmseagy]
    gtlmjyps = gbbgmzhg[gbmseagy : gbmseagy + gewaoedm]
    hracciou = gbbgmzhg[gbmseagy + gewaoedm :]
    return hracciou + gtlmjyps + groqhgzv


def ydrstpik(igtymlbs):
    ijhmanek = []
    indutyha = "aeiou"
    for iotknxdc in igtymlbs:
        jhxrcspt = iotknxdc.lower()
        if jhxrcspt in indutyha:
            jhxsiuab = indutyha.index(jhxrcspt)
            jifwqcyq = indutyha[(jhxsiuab + 1) % 5]
            if iotknxdc.isupper():
                jifwqcyq = jifwqcyq.upper()
            ijhmanek.append(jifwqcyq)
        else:
            ijhmanek.append(iotknxdc)
    return "".join(ijhmanek)


def klhgcxni(jzggjork):
    khhazkxe = 4
    lfdqtuzo = []
    for lkmnhhax in range(0, len(jzggjork), khhazkxe):
        lfdqtuzo.append(jzggjork[lkmnhhax : lkmnhhax + khhazkxe][::-1])
    return "".join(lfdqtuzo)


def ozkqgziw(lpzxjkap):
    mvzzvnfz = 3
    whowqpmp = 1
    ncpckech = []
    for nuvoaafb in range(0, len(lpzxjkap), mvzzvnfz):
        odvpsxlz = lpzxjkap[nuvoaafb : nuvoaafb + mvzzvnfz]
        if len(odvpsxlz) == mvzzvnfz:
            ncpckech.append(odvpsxlz[whowqpmp:] + odvpsxlz[:whowqpmp])
        else:
            ncpckech.append(odvpsxlz)
    return "".join(ncpckech)


def uvecdbju(onqsfpbb):
    phpdylcm = qfilztck(onqsfpbb, -4)
    plyvbmzj = vrenytsw(phpdylcm)
    pwqplzvh = ibowfrtd(plyvbmzj)
    qtppqbgj = naggtfei(pwqplzvh)
    reqyvvrq = plofhkvj(qtppqbgj, -3)
    rubwgbtq = syxajdbg(reqyvvrq)
    rwpktdea = ydrstpik(rubwgbtq)
    sfzhzjhk = klhgcxni(rwpktdea)
    snjutimu = qfilztck(sfzhzjhk, -7)
    thfutxzo = ozkqgziw(snjutimu)
    return thfutxzo


if __name__ == "__main__":
    tlmlltdh = 'pcY{b_qkOkolb}ya_PUjNpYjo3_WrH'
    #print(uvecdbju(tlmlltdh))

# pcY{b_qkOkolb}ya_PUjNpYjo3_WrH