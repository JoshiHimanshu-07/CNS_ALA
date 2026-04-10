from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization
from cryptography.exceptions import InvalidSignature


# Step 1: Generate Public and Private Key Pair
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()


# Step 2: Message to be Signed
message = b"Hello, this is a digital signature example."


# Step 3: Sign the Message using Private Key
signature = private_key.sign(
    message,
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)

print("Digital Signature Generated Successfully!")
print("Signature:", signature.hex())


# Step 4: Verify Signature using Public Key
try:
    public_key.verify(
        signature,
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print("\nSignature Verified Successfully!")
    print("Message is Authentic and Not Modified.")

except InvalidSignature:
    print("\nSignature Verification Failed!")
    print("Message has been modified or signature is invalid.")