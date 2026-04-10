import hmac
import hashlib

# Shared secret key (known by sender and receiver)
secret_key = b"my_secret_key"

# ---------------- SENDER SIDE ----------------
def sender(message):
    mac = hmac.new(secret_key, message.encode(), hashlib.sha256).hexdigest()
    print("----- SENDER SIDE -----")
    print("Message:", message)
    print("Generated MAC:", mac)
    return mac

# ---------------- RECEIVER SIDE ----------------
def receiver(received_message, received_mac):
    new_mac = hmac.new(secret_key, received_message.encode(), hashlib.sha256).hexdigest()

    print("\n----- RECEIVER SIDE -----")
    print("Received Message:", received_message)
    print("Received MAC:", received_mac)
    print("Generated MAC for Verification:", new_mac)

    if hmac.compare_digest(received_mac, new_mac):
        print("\nMAC Verified Successfully!")
        print("Message is authentic and not modified.")
    else:
        print("\nMAC Verification Failed!")
        print("Message has been tampered with.")

# Main Program
message = "Hello Receiver, this is a secure message."

# Sender generates MAC
mac_value = sender(message)

# Receiver verifies MAC
receiver("Hello Receiver, this is hacked message.", mac_value)
