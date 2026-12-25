import string

sentence = input("Введіть речення (щонайменше 7 слів): ")
words = [w.strip(string.punctuation) for w in sentence.split() if w.strip(string.punctuation)]

while len(words) < 7:
    sentence = input("Помилка! У реченні має бути щонайменше 7 слів. Введіть ще раз: ")
    words = [w.strip(string.punctuation) for w in sentence.split() if w.strip(string.punctuation)]

sorted_words = sorted(words, key=len)

print("Слова в порядку неспадання довжин:")
for word in sorted_words:
    print(f"{word} ({len(word)})")