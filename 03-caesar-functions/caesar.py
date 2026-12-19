
ALPHABET_SIZE: int = 26


# Shift one character
def shift_char(character: str, key: int) -> str:
    if character.isalpha():
        if character.isupper():
            start: int = ord("A")
        else:
            start: int = ord("a")

        shifted: int = (ord(character) - start + key) % ALPHABET_SIZE

        return chr(start + shifted)

    else:
        return character


# Encrypt the message
def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    character: str

    for character in message:
        ciphertext += shift_char(character, key)

    return ciphertext


# Decrypt the message
def decrypt(ciphertext: str, key: int) -> str:
    plaintext: str = encrypt(ciphertext, -key)

    return plaintext


# Main program
message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = encrypt(message, key)

print("Ciphertext:", ciphertext)

plaintext: str = decrypt(ciphertext, key)

print("Plaintext:", plaintext)

assert plaintext == message
