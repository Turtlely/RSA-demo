def extended_euclidean_algorithm(a, b):
    """
    Calculates the GCD of a and b, and the coefficients x and y
    such that ax + by = gcd(a, b).
    """
    if a == 0:
        return b, 0, 1
    else:
        gcd, x1, y1 = extended_euclidean_algorithm(b % a, a)
        x = y1 - (b // a) * x1
        y = x1
        return gcd, x, y

def chunk_message(message, chunk_size):
    """Split message into chunks that fit within modulus n"""
    message_bytes = message.encode('utf-8')
    chunks = []
    for i in range(0, len(message_bytes), chunk_size):
        chunk = message_bytes[i:i + chunk_size]
        # Pad chunk with zeros if needed
        if len(chunk) < chunk_size:
            chunk = chunk + b'\x00' * (chunk_size - len(chunk))
        chunks.append(int.from_bytes(chunk, byteorder='big'))
    return chunks

def join_chunks(chunks, chunk_size):
    """Join chunks back into a message"""
    message_bytes = b''
    for chunk in chunks:
        # Calculate minimum bytes needed for this chunk
        bytes_needed = (chunk.bit_length() + 7) // 8
        chunk_bytes = chunk.to_bytes(bytes_needed, byteorder='big')
        # Remove padding
        chunk_bytes = chunk_bytes.rstrip(b'\x00')
        message_bytes += chunk_bytes
    return message_bytes.decode('utf-8')

# Message to encrypt
message = "Hello World!"
print("Original Message:", message)

# Pick two prime numbers p and q
p = 61
q = 53

# Compute n and phi
n = p * q
phi = (p - 1) * (q - 1)

# Choose e (relatively prime to phi)
e = 17

# Calculate private key d using extended Euclidean algorithm
gcd, x, y = extended_euclidean_algorithm(e, phi)
if gcd != 1:
    raise Exception("e and phi are not coprime")
d = x % phi

# Store keys
public_key = (e, n)
private_key = (d, n)
print("Public Key (e, n):", public_key)
print("Private Key (d, n):", private_key)

# Convert each character to a number and encrypt individually
encrypted_chars = []
for char in message:
    # Convert character to number (its ASCII value)
    m = ord(char)
    # Encrypt
    c = pow(m, e, n)
    encrypted_chars.append(c)

print("Encrypted chars:", encrypted_chars)

# Decrypt each number and convert back to character
decrypted_message = ""
for c in encrypted_chars:
    # Decrypt
    m = pow(c, d, n)
    # Convert number back to character
    char = chr(m)
    decrypted_message += char

print("Decrypted Message:", decrypted_message)
