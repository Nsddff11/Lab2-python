def first_occurrences():
    word = input("Введіть слово з латинських літер: ").strip()
    while not word or not all('a' <= ch.lower() <= 'z' for ch in word):
        word = input("Помилка! Введіть слово лише з латинських літер: ").strip()

    char_set = set(word)
    result_list = []

    for ch in word:
        if ch in char_set and ch not in result_list:
            result_list.append(ch)

    print("Початкова множина символів:", char_set)
    print("Перші входження зі збереженням порядку:", "".join(result_list))
    print("Результуючий список:", result_list)
    print("Результуюча множина:", set(result_list))
    return result_list


first_occurrences()