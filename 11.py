def count_letters(text: str) -> tuple[int, int]:
    """Подсчитывает количество гласных и согласных букв в тексте."""
    vowels = set("аеёиоуыэюяaeiouy")
    vowels_count = 0
    consonants_count = 0

    for char in text.lower():
        if char.isalpha():
            if char in vowels:
                vowels_count += 1
            else:
                consonants_count += 1

    return vowels_count, consonants_count


# Использование
text = input("Введите текст: ")
vowels, consonants = count_letters(text)

print(f"Гласных: {vowels}")
print(f"Согласных: {consonants}")
