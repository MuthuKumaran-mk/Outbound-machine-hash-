from Crypto.Cipher import DES3
import base64
import sys

def unpad(s):
    return s[:-s[-1]]

# Read base64 string from file
with open(sys.argv[1], 'r') as f:
    encrypted_b64 = f.read().strip()

# DES3 key
des_key = b'rcmail-!24ByteDESkey*Str'

# Decode base64
encrypted_bytes = base64.b64decode(encrypted_b64)
iv = encrypted_bytes[:8]
ciphertext = encrypted_bytes[8:]

# Create cipher and decrypt
cipher = DES3.new(des_key, DES3.MODE_CBC, iv)
decrypted_bytes = cipher.decrypt(ciphertext)
password = unpad(decrypted_bytes)

print("Decrypted password:", password.decode())