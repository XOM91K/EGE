import base64
s = 'VjJ0ak1WUXlVblJVV0d4b1VrZFNjRlpyV2twa01XdDVUVlprYkdKVldrbFpNM0JIVjFVd2QxTnFWbFZXVjJoVFdrUkdjMDVzUm5WVWJHeHNZVEZ2ZUZaR1dtOVZiVlpIWWtac1ZsZElRbWhWYlhCdlRsWmtXV05ITld4aVIzY3lWVEZTUzFSc1pFVlJWR3M5'
for x in range(10):
    s = base64.b64decode(s).decode()
    print(s)