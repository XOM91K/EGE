import subprocess
s = open('/Users/zarif/ff/rockyou.txt', 'rb').readlines()
enc = open('secret_9.txt.enc', 'rb').read()
for x in s:
    x = x.decode('latin-1').strip()
    get = subprocess.run(['openssl', 'enc', '-d', '-aes-256-cbc', '-k', x], input=enc, capture_output=True).stdout
    if b'vsosh' in get:
        print(get)
        print(x)
        break