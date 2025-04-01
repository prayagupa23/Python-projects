import random
import string

def generate_password(length=6):
    password = string.ascii_uppercase + string.digits + string.punctuation
    return ''.join(random.choice(password) for _ in range(length))