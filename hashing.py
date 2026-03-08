import hashlib

def hash_password(password):
    salt = "secure_salt"
    combined = password + salt
    return hashlib.sha256(combined.encode()).hexdigest()