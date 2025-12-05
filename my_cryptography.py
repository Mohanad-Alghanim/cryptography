import os
from cryptography.fernet import Fernet

# 1. Key Management (Load or Create)
if os.path.exists("my_secret.key"):
    key = open("my_secret.key", "rb").read()
else:
    key = Fernet.generate_key()
    open("my_secret.key", "wb").write(key)

f = Fernet(key)

# 2. User Menu
print("--- Secure Message Tool ---")
choice = input("Do you want to (1) Encrypt or (2) Decrypt? Enter 1 or 2: ")

if choice == '1':
    # Encryption Mode
    text = input("Enter text to encrypt: ")
    encrypted = f.encrypt(text.encode())
    # We use .decode() here to print it as a clean string for easier copying
    print(f"\nEncrypted result (Copy this):\n{encrypted.decode()}")

elif choice == '2':
    # Decryption Mode
    token = input("Paste the encrypted text here: ")
    try:
        decrypted = f.decrypt(token.encode()).decode()
        print(f"\nDecrypted result:\n{decrypted}")
    except Exception:
        print("\nError: Cannot decrypt. Wrong key or invalid text.")

else:
    print("Invalid choice.")
