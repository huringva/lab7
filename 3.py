def vigenere_cipher(text, key, encrypt=True):
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    result = ""
    key_index = 0

    # Приводим ключ к нижнему регистру
    key = key.lower()

    for char in text:
        if char.isalpha():
            # Определяем сдвиг на основе текущего символа ключа
            shift = alphabet.index(key[key_index % len(key)])

            # Если расшифровываем, сдвиг должен быть отрицательным
            if not encrypt:
                shift = -shift

            # Если буква заглавная, работаем с заглавным алфавитом
            if char.isupper():
                current_alphabet = alphabet.upper()
            else:
                current_alphabet = alphabet

            # Шифруем/дешифруем букву
            char_index = current_alphabet.index(char)
            new_index = (char_index + shift) % 26
            result += current_alphabet[new_index]

            # Переходим к следующей букве ключа
            key_index += 1
        else:
            # Небуквенные символы (пробелы, знаки препинания) оставляем без изменений
            result += char

    return result


# Тестирование
text = "Hello World"
key = "key"

encrypted = vigenere_cipher(text, key, encrypt=True)
print(f"Зашифровано: {encrypted}")  # Ожидается: Rijvs Uyvjn

decrypted = vigenere_cipher(encrypted, key, encrypt=False)
print(f"Расшифровано: {decrypted}")  # Ожидается: Hello World
