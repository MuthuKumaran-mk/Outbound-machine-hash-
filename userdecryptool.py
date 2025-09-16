import base64
import re
import sys

def clean_base64(input_string):
    # Remove non-alphabet characters (CyberChef-style)
    allowed_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="
    return ''.join(c for c in input_string if c in allowed_chars)

def decode_base64(input_string):
    try:
        # Clean input
        cleaned = clean_base64(input_string)

        # Add padding if missing
        missing_padding = len(cleaned) % 4
        if missing_padding:
            cleaned += '=' * (4 - missing_padding)

        # Decode
        decoded_bytes = base64.b64decode(cleaned)
        return decoded_bytes.decode('utf-8', errors='replace')
    except Exception as e:
        return f"Error decoding: {e}"

# Usage: python3 decode_b64.py input.txt
if len(sys.argv) != 2:
    print("Usage: python3 decode_b64.py <input_file>")
    sys.exit(1)

with open(sys.argv[1], 'r') as f:
    encoded = f.read().strip()

decoded = decode_base64(encoded)
print("Decoded string:", decoded)