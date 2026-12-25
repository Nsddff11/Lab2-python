def insert_at_odd_positions():
    lst = input("Введіть елементи списку через пробіл: ").split()
    new_elem = input("Введіть новий елемент для вставки: ")

    result = []
    for i, item in enumerate(lst):
        result.append(item)
        if i < len(lst) - 1:
            result.append(new_elem)

    if len(result) % 2 == 1:
        result.append(new_elem)

    print("Початковий список:", lst)
    print("Результат після вставки на непарні індекси:", result)
    return result


insert_at_odd_positions()