
ALPHABET_SIZE: int = 26


#Shift one character
def shift_char(character: str, key: int) -> str:
    shifted: int

    if "A" <= character <= "Z":
        shifted = ord(character) + key

        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE

        if shifted < ord("A"):
            shifted += ALPHABET_SIZE

        return chr(shifted)

    elif "a" <= character <= "z":
        shifted = ord(character) + key

        if shifted > ord("z"):
            shifted -= ALPHABET_SIZE

        if shifted < ord("a"):
            shifted += ALPHABET_SIZE

        return chr(shifted)

    else:
        return character


# Encrypt the message
def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    character: str

    for character in message:
        ciphertext += shift_char(character, key)

    return ciphertext


# Step 3: Decrypt the message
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
