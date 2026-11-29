import json

def is_valid_json(json_string):
    try:
        # Метод loads() пытается распарсить строку.
        # Если строка некорректна, он вызовет исключение JSONDecodeError.
        json.loads(json_string)
        return True
    except json.JSONDecodeError:
        return False

# Тестирование
valid_json = '{"name": "Ivan", "age": 25, "city": "Moscow"}'
invalid_json = '{"name": "Ivan", "age": 25, "city": "Moscow"' # Нет закрывающей скобки
invalid_json_2 = "{'name': 'Ivan'}" # Использованы одинарные кавычки вместо двойных

print(f"Строка 1 корректна? {is_valid_json(valid_json)}")       # True
print(f"Строка 2 корректна? {is_valid_json(invalid_json)}")     # False
print(f"Строка 3 корректна? {is_valid_json(invalid_json_2)}")   # False
