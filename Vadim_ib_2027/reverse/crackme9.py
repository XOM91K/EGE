# Generate serial for name 'Margo of Novigrad'

def IlIlIIIIlIIlIllll (IIIlIlIIlIIlIlIII ):return sum (ord (IIIlIIIlIlIIIIlIl )for IIIlIIIlIlIIIIlIl in IIIlIlIIlIIlIlIII )
def IlllIIlIIlllIIlll (IIIllIlllIIllIllI ,IlIIlIIIlIlllIlIl ):
	IIIIIlllIllIllIll =IlIIlIIIlIlllIlIl ;IIIIIllIllIIlIIll ='allpower';IllIIlIlIlIlIIlIl =2 ;IIlIIIllllIllIIll =3
	for IlIlIIIIlIIIIIlII in range (0 ,len (IIIIIllIllIIlIIll ),IllIIlIlIlIlIIlIl ):
		IIIIlllIlIIIlIIlI =IIIIIllIllIIlIIll [IlIlIIIIlIIIIIlII :IlIlIIIIlIIIIIlII +IllIIlIlIlIlIIlIl ];IlIlIlIIIIllIIIll =IlIlIIIIlIIlIllll (IIIIlllIlIIIlIIlI )^IlIlIIIIlIIlIllll (IIIllIlllIIllIllI );IIIIlllIIlIllIlll =IlIlIlIIIIllIIIll <<IIlIIIllllIllIIll ;IlIIIllllllIllIlI =format (IIIIlllIIlIllIlll ,'x')
		if IIIIIlllIllIllIll .startswith (IlIIIllllllIllIlI ):IIIIIlllIllIllIll =IIIIIlllIllIllIll [len (IlIIIllllllIllIlI ):]
		else :return False
	return not IIIIIlllIllIllIll
def IlIlIIlIIlIllllll ():
	print ('Young magician, you want to get your hands on ancient magic!');IIIllIIIIIlllIllI =input ('Spell out your name, you - seeking power : ');IIIIIlllIllIIlIll =input ('\nTry to reverse my ancient spell, if you prepared enough, my friend, pass here the valid secret phrase : ');IIIIIlllIllIIlIll =IIIIIlllIllIIlIll [6 :-1 ].replace ('-','')
	if IlllIIlIIlllIIlll (IIIllIIIIIlllIllI ,IIIIIlllIllIIlIll ):print ("Young soul, you've learned the spell and seized the power!")
	else :print ('Young soul, you failed, try luck again if brave ...')
if __name__ =='__main__':IlIlIIlIIlIllllll ()