import jwt, base64
token = 'eyJ1c2VybmFtZSI6InF3ZSIsInJvbGUiOiJ1c2VyIn0=.f7c142f15472bf3e2124bf7ab0ffab4b44f8de33f627f0978b1d704be5f83b57'
#print(jwt.get_unverified_header(token))
#print(jwt.decode(token, options={'verify_signature': False}))
t = token.split('.')
print(base64.b64decode(t[0]))
print(base64.b64decode(t[1]))
