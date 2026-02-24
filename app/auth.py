# This file contains:
# Password hashing function
# Password verify function
# Get current user function
# Login helper
# Session logic
# Everything related to security goes here.
# Only authentication-related functions.


from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)
