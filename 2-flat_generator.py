import types


def flat_generator(list_of_lists):
    for inner_list in list_of_lists:
        for item in inner_list:
            yield item

list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

# Вывод итогового результата
print("Итоговый результат:", list(flat_generator(list_of_lists_1)))