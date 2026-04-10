import hashlib


# Function to generate hashes
def generate_hashes(text):
    sha1_hash = hashlib.sha1(text.encode()).hexdigest()
    sha256_hash = hashlib.sha256(text.encode()).hexdigest()
    sha512_hash = hashlib.sha512(text.encode()).hexdigest()

    return sha1_hash, sha256_hash, sha512_hash


# Original and modified input
original_text = "Hello World"
modified_text = "Hello world"   # small change: W -> w


# Generate hashes
orig_sha1, orig_sha256, orig_sha512 = generate_hashes(original_text)
mod_sha1, mod_sha256, mod_sha512 = generate_hashes(modified_text)


# Display results
print("----- ORIGINAL INPUT -----")
print("Input:", original_text)
print("SHA-1   :", orig_sha1)
print("SHA-256 :", orig_sha256)
print("SHA-512 :", orig_sha512)

print("\n----- MODIFIED INPUT -----")
print("Input:", modified_text)
print("SHA-1   :", mod_sha1)
print("SHA-256 :", mod_sha256)
print("SHA-512 :", mod_sha512)


# Compare avalanche effect
print("\n----- OBSERVATION -----")
print("A small change in input causes a completely different hash output.")
print("This demonstrates the Avalanche Effect.")

