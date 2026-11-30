import subprocess
pas = open('/Users/zarif/ff/rockyou.txt', encoding='latin-1').readlines()
txt = open('secret_10-2.txt.enc', 'rb').read()
key = open('alice_private_10.pem').read()
for x in pas:
    x = x.strip()
    get = subprocess.run(['openssl', 'pkeyutl', '-decrypt', '-inkey', key,
                          '-passin', f'pass:{x}'], input=txt, capture_output=True).stdout
    if b'vsosh' in get:
        print(get)
        break