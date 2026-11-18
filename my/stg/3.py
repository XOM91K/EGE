# # ôèÛûòüÇùõÙÇèËÂØ§Øÿßçòüßýò£ÇýØÿ¡¬
# print(ord('{') ^ ord('ô'))
# for x in 'ôèÛûòüÇùõÙÇèËÂØ§Øÿßçòüßýò£ÇýØÿ¡¬':
#     print(chr(ord(x) ^ 143), end='')
import urllib.parse
d = urllib.parse.unquote('%F3%EF%DC%FC%F5%FB%C0%FE%F2%DE%C0%EF%CC%C5%DF%A0%DF%FC%D3%EF%DB%EF%DC%AF').encode()
d = list(d)
d = 'óïÜüõûÀþòÞÀïÌÅß ßüÓïÛïÜ¯

for x in range(0, 256):
    r = []
    for y in d:
        r.append(x ^ ord(y))
    print(bytes(r).decode('latin-1'))