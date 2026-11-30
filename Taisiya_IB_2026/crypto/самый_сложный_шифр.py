import base64 as ozsrqkzo


def yjgehgch(yucvcosy):
    effxamwd = []
    for xuitgkgt in yucvcosy:
        if xuitgkgt.isascii() and xuitgkgt.isalpha():
            yfntzofy = ord("A") if xuitgkgt.isupper() else ord("a")
            isnhphhe = (ord(xuitgkgt) - yfntzofy - 4) % 26 # было + 4
            effxamwd.append(chr(yfntzofy + isnhphhe))
        else:
            effxamwd.append(xuitgkgt)
    return "".join(effxamwd)


def hcpkpsnh(ogsqtncm):
    rkxuicni = []
    for yfofxakd in ogsqtncm:
        if yfofxakd.isascii() and yfofxakd.isalpha():
            sdefdwsj = ord("A") if yfofxakd.isupper() else ord("a")
            jvkjzpsx = ord(yfofxakd) - sdefdwsj
            if jvkjzpsx < 21:
                iviukkvo = (jvkjzpsx // 3) * 3 + (jvkjzpsx % 3 - 1) % 3 # (jvkjzpsx // 3) * 3 + (jvkjzpsx % 3 + 1) % 3
            else:
                iviukkvo = 21 + (jvkjzpsx - 21 - 1) % 5 # 21 + (jvkjzpsx - 21 + 1) % 5
            rkxuicni.append(chr(sdefdwsj + iviukkvo))
        else:
            rkxuicni.append(yfofxakd)
    return "".join(rkxuicni)
# print(hcpkpsnh('ifjjm xmpje')) # ifjjm xmpje

def yqcpyhje(qabwejxp):
    jheebyml = 4
    ypduyell = -1
    kahgyycr = []
    for tmomihfu in range(0, len(qabwejxp), jheebyml):
        ypeikbrf = qabwejxp[tmomihfu : tmomihfu + jheebyml]
        if len(ypeikbrf) == jheebyml:
            kahgyycr.append(ypeikbrf[ypduyell:] + ypeikbrf[:ypduyell])
        else:
            kahgyycr.append(ypeikbrf)
    return "".join(kahgyycr)


def ntvmymes(wzgfanao):
    zwsxvhwu = wzgfanao.encode("utf-8")
    rbznhexj = ozsrqkzo.b64decode(zwsxvhwu)
    return rbznhexj.decode("ascii")


def xbqclbpz(buwcbosr):
    fqlhdiqy = []
    for omokcaah in buwcbosr:
        if omokcaah.isascii() and omokcaah.isalpha():
            xdffmxxl = ord("A") if omokcaah.isupper() else ord("a")
            gzcivyxg = (ord(omokcaah) - xdffmxxl - 9) % 26 # было + 9
            fqlhdiqy.append(chr(xdffmxxl + gzcivyxg))
        else:
            fqlhdiqy.append(omokcaah)
    return "".join(fqlhdiqy)


def csucqcqq(jmpdzzup):
    sjcudwhl = 5
    vfzixgui = -2
    ovbhshvq = []
    for eapaipjs in range(0, len(jmpdzzup), sjcudwhl):
        ojwrbepi = jmpdzzup[eapaipjs : eapaipjs + sjcudwhl]
        if len(ojwrbepi) == sjcudwhl:
            ovbhshvq.append(ojwrbepi[vfzixgui:] + ojwrbepi[:vfzixgui])
        else:
            ovbhshvq.append(ojwrbepi)
    return "".join(ovbhshvq)


def jeattttk(uutiifqt):
    siwtsmpz = uutiifqt.encode("utf-8")
    xzmylviq = ozsrqkzo.b32decode(siwtsmpz)
    return xzmylviq.decode("ascii")


def plcghbgo(sumiaqyo):
    rnaqwkdx = []
    for eqwzyxwa in sumiaqyo:
        if eqwzyxwa.isascii() and eqwzyxwa.isalpha():
            hbktycwh = ord("A") if eqwzyxwa.isupper() else ord("a")
            qcgiiauv = ord(eqwzyxwa) - hbktycwh
            if qcgiiauv < 13:
                aigwdehq = (qcgiiauv - 2) % 13
            else:
                aigwdehq = 13 + (qcgiiauv - 13 - 3) % 13
            rnaqwkdx.append(chr(hbktycwh + aigwdehq))
        else:
            rnaqwkdx.append(eqwzyxwa)
    return "".join(rnaqwkdx)

def jpbppsfo(qyzvmofp):
    ufqsdeog = 3
    cufddzbu = -1
    zyoaoxzk = []
    for qbwekomr in range(0, len(qyzvmofp), ufqsdeog):
        whigjhai = qyzvmofp[qbwekomr : qbwekomr + ufqsdeog]
        if len(whigjhai) == ufqsdeog:
            zyoaoxzk.append(whigjhai[cufddzbu:] + whigjhai[:cufddzbu])
        else:
            zyoaoxzk.append(whigjhai)
    return "".join(zyoaoxzk)


def rpxostji(xbnchfgx):
    vdkfodet = xbnchfgx.encode("utf-8")
    ehuhtjlm = ozsrqkzo.b16decode(vdkfodet)
    return ehuhtjlm.decode("ascii")


def zqrwmooc(d):
    d = rpxostji(d)
    d = jpbppsfo(d)
    d = plcghbgo(d)
    d = jeattttk(d)
    d = csucqcqq(d)
    d = xbqclbpz(d)
    d = ntvmymes(d)
    d = yqcpyhje(d)
    d = hcpkpsnh(d)
    d = yjgehgch(d)
    #
    #
    #
    #
    #
    #
    #
    #
    #
    #
    return d


if __name__ == "__main__":
    gmumxvrn = '47324B3233495553564559443533435155464932464D48364C4F494B32584A51454E5A595A555A51355648454546593534504B565447584B4C435859333334515952585247575955445A4C4B4258554B57335A51364D324A47553D3D3D3D3D3D'
    print(zqrwmooc(gmumxvrn))

# 47324B3233495553564559443533435155464932464D48364C4F494B32584A51454E5A595A555A51355648454546593534504B565447584B4C435859333334515952585247575955445A4C4B4258554B57335A51364D324A47553D3D3D3D3D3D