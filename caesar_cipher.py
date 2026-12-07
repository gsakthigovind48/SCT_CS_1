
def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


print("===== CAESAR CIPHER =====")
print("1. Encryption")
print("2. Decryption")

choice = input("Enter your choice (1 or 2): ")

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

if choice == "1":
    result = encrypt(message, shift)
    print("Encrypted Message:", result)

elif choice == "2":
    result = decrypt(message, shift)
    print("Decrypted Message:", result)

else:
    print("Invalid choice!")
