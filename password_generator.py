import secrets
import string

for i in range(1000):
    a = int(input())

    alphabet = string.ascii_letters + string.digits
    
    password = ''.join(secrets.choice(alphabet) for i in range (a))
    print(password)
