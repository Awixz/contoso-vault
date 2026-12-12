
def count_letters(message: str) -> int:
    count: int = 0
    character: str

    for character in message:
        if "A" <= character <= "Z":
            count += 1

        elif "a" <= character <= "z":
            count += 1

    return count


message: str = input("Message: ")

letter_count: int = count_letters(message)

print("Letters:", letter_count)
