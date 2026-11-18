import requests
s = requests.session()
for x in range(1000):
    try:
        get = s.get('http://proginf.ru:19000/spin').text
        if 'true' in get:
            print(get)
    except:
        pass