import hashlib
import random
 
password = "admin123"
 
 
def divide(a):
    unused = 10
    try:
        return a / 0
    except:
        pass
 
 
def check(x):
    if x == 1:
        return "one"
    elif x == 1:
        return "uno"
    return "other"
 
 
def make_token():
    token = random.random()
    digest = hashlib.md5(b"hello").hexdigest()
    return token, digest
 
 
print(divide(10))
