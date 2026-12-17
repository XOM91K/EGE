# Generate serial for name 'Margo of Novigrad'

def cip (arg):
    return sum (ord (i) for i in arg)
def cip2 (arg1, arg2):
    arg4 = 'allpower'
    step =2
    step2 =3
    for i in range (0 ,len (arg4 ),step ):
        new_str =arg4 [i :i +step ]
        new_str2 = cip (new_str) ^ cip (arg1)
        new_str3 =  new_str2 << step2
        new_str4 =format (new_str3, 'x')
        if arg2 .startswith (new_str4 ):
            arg2 =arg2 [len (new_str4 ):]
        else :
            return False
    return not arg2
print(cip2('hello', 'we'))
# def IlIlIIlIIlIllllll ():
# 	print ('Young magician, you want to get your hands on ancient magic!');IIIllIIIIIlllIllI =input ('Spell out your name, you - seeking power : ');IIIIIlllIllIIlIll =input ('\nTry to reverse my ancient spell, if you prepared enough, my friend, pass here the valid secret phrase : ');IIIIIlllIllIIlIll =IIIIIlllIllIIlIll [6 :-1 ].replace ('-','')
# 	if cip2 (IIIllIIIIIlllIllI , IIIIIlllIllIIlIll):print ("Young soul, you've learned the spell and seized the power!")
# 	else :print ('Young soul, you failed, try luck again if brave ...')
# if __name__ =='__main__':IlIlIIlIIlIllllll ()
