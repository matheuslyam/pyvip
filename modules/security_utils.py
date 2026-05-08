from cryptography.fernet import Fernet
import os
from typing import Optional

# Use a fixed key for development or load from env in production
# In a real scenario, this should be in .env
# For this implementation, we'll try to load from env or generate/use a default dev key
def get_key():
    key = os.getenv("ENCRYPTION_KEY")
    if not key:
        # Dev fallback: load or generate a local key file (never commit secret.key)
        if os.path.exists("secret.key"):
            with open("secret.key", "rb") as key_file:
                key = key_file.read()
        else:
            key = Fernet.generate_key()
            with open("secret.key", "wb") as key_file:
                key_file.write(key)
    return key

_cipher_suite = None

def get_cipher_suite():
    global _cipher_suite
    if _cipher_suite is None:
        key = get_key()
        _cipher_suite = Fernet(key)
    return _cipher_suite

def encrypt_value(value: str) -> Optional[str]:
    """Encrypts a string value."""
    if not value: return None
    cipher = get_cipher_suite()
    encrypted_text = cipher.encrypt(value.encode())
    return encrypted_text.decode()

def decrypt_value(token: str) -> Optional[str]:
    """Decrypts a string value."""
    if not token: return None
    cipher = get_cipher_suite()
    decrypted_text = cipher.decrypt(token.encode())
    return decrypted_text.decode()
