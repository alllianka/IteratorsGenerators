class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.outer_index = 0
        self.inner_index = 0

    def __iter__(self):
        print('The cycle starts')
        return self

    def __next__(self):
        # Продвигаемся, пока не найдём следующий элемент или не закончится всё
        while self.outer_index < len(self.list_of_list):
            if self.inner_index < len(self.list_of_list[self.outer_index]):
                # Берём текущий элемент из вложенного списка
                item = self.list_of_list[self.outer_index][self.inner_index]
                self.inner_index += 1
                return item
            else:
                # Переходим к следующему подсписку
                self.outer_index += 1
                self.inner_index = 0

        # Если всё пройдено — завершаем итерацию
        print('The cycle ends')
        raise StopIteration

list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

# Создаём итератор
it = FlatIterator(list_of_lists_1)

# Преобразуем его в список — это вызовет все __next__ до StopIteration
result = list(it)

# Выводим итоговый результат
print("Итоговый список:", result)



