def average_num(list_num: list) -> float:
    for ind, el in enumerate(list_num):
        if not isinstance(el, int | float):
            try:
                list_num[ind] = int(el)
            except:
                return "Bad request"
    return round(sum(list_num) / len(list_num), 2)
assert average_num([1, 1]) == 1 # Проверка целых чисел
assert average_num([2.5, 3.5]) == 3 # Проверка чисел с плавающей точкой
assert average_num([10]) == 10#  Проверка одного числа
assert average_num([-2, -4, -6]) == -4 # Проверка отрицательных чисел
assert average_num([1, 2.5, 3]) == 2.17  # Проверка смешанных чисел (целые и дробные)
assert average_num(["1", "2", "3"]) == 2#  Проверка строки, которая может стать числом
assert average_num(["abc", 1, 2]) == "Bad request" # 7. Проверка текст, который нельзя превратить в число


