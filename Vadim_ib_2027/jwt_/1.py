from sympy.codegen import algorithms

s = 'eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VybmFtZSI6InF3ZSIsImFkbWluIjpmYWxzZX0.USFKdJmFt-lWzIUf8yN7tRCny_PuHkpswcMle5foT2flPZJc_mCoTUtnktBhxYkoyh6vCjLPWPTDQkF9T3s6p6mLX9YggesGYAAMp2GARaWZQG8snRS2O_5RsdhuWoGk6vEa-MBx0heYOPIW8AGiEA5-UjyGJ0KefS0FRO97y3OhFcWwg7iV1dly4FRA8APybhH8TZyD9ZTOMVJ75sP4cJT6BmwZZsmr9aAmvsEFUpixqpx5qMBJwvT63UYf1mBgJu9PNNwjcTgqHfbs8P0uTjGS3niedAUfA2KHJVOD9XystFP9Y6hW6mN6cntoVPumr27BcKrIREI2p-tRU507XQ'
import jwt, base64
print(jwt.decode(s, options={'verify_signature': False}))
#jwt.decode()
print(jwt.get_unverified_header(s))
print(jwt.encode({'username': 'qwe', 'admin': True}, key=None, algorithm=None))