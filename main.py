
print("===== CAESAR CIPHER =====")

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

# Encryption
encrypted = ""

for char in message:
    if char.isupper():
        encrypted += chr((ord(char) - 65 + shift) % 26 + 65)
    elif char.islower():
        encrypted += chr((ord(char) - 97 + shift) % 26 + 97)
    else:
        encrypted += char

print("\nEncrypted Message:", encrypted)

# Decryption
decrypted = ""

for char in encrypted:
    if char.isupper():
        decrypted += chr((ord(char) - 65 - shift) % 26 + 65)
    elif char.islower():
        decrypted += chr((ord(char) - 97 - shift) % 26 + 97)
    else:
        decrypted += char

print("Decrypted Message:", decrypted)

print("\nProgram Completed Successfully!")
