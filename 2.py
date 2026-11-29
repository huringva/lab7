import re
from collections import Counter

text = """Python — это мощный язык программирования.Python используется для анализа данных, веб-разработки и искусственного интеллекта. 
Многие выбирают Python за его простоту."""

# 1. Приводим текст к нижнему регистру и извлекаем только слова (буквы)
# \b\w+\b - регулярное выражение, которое находит целые слова (игнорируя знаки препинания)
words = re.findall(r'\b\w+\b', text.lower())

# 2. Подсчитываем частоту с помощью Counter
word_counts = Counter(words)

# 3. Получаем топ-10 самых частых слов
top_10 = word_counts.most_common(10)

print("Топ-10 слов:")
for word, count in top_10:
    print(f"{word}: {count} раз")
