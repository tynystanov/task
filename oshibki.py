# 1 Представьте Вы хотите взять какой-то набор данных и переконвертировать его в SET для удаления дубликатов,
#  в Classroom возьмите values и проверьте каждый ли элемент доступен для конвертации. 
# Создайте список. Проитерируйте values. Если объект в списке можно переконвертировать добавьте True
#  в новый список иначе добавьте False. После, с помощью функции all() скажите можно ли конвертировать values в SET?

# values = ("Razakov 32", 10, 1005, ["tables", "chairs"], 23.00)

# results = []

# for item in values:
#     try:
#         set(item)
#         results.append(True)
#     except TypeError:
#         results.append(False)
# convert_all = all(results)

# print("Результаты конверсии:", results)
# print("Можно ли конвертировать все в set?", convert_all)

# a = set()
# for i in range(5):
#     i = int(input("Sifry:   "))
#     a.add(i)
# min_chislo = min(a)
# print(min_chislo)
    

# 3 Представим Вы создали сайт онлайн курсов по Python.
#  Ваша задача спросить у пользователя Python ФУНКЦИЮ и если такая есть исполнить и 
# вернуть пользователю результат иначе сказать что в Python такой функции нет!

# a = input("Python ФУНКЦИЮ")

# спросить эту задачу как выполнить 

# 4 Вы работаете в Банке и пишите программу которая считает % для кредита. 
# Спросите у пользователя сумму займа(не меньше 50 000) 
# и посчитайте сколько нужно будет вернуть если % = 3.47, результат округлите до 2 чисел после точки. 
# Формула подсчёта переплаты: Сумма * (% / 100)

# a = float(input("сумму займа: "))
# if a<50000:
#     print("Сумма займа должна быть не меньше 50 000!") 
# else:
#     b = 3.47
#     prosenty = (a*(b/100))
#     print(round(prosenty,2))
#     summa = prosenty + a
#     print(round(summa,2))

# 1 Напишите код где есть TypeError,IndexError,NameError.

# a = "1" 
# b = 1   
# try:
#     result = a + b  
# except TypeError as e:
#     print(f"TypeError: {e}")

# a = [1, 2, 3]
# try:
#     print(a[4])  
# except IndexError as e:
#     print(f"IndexError: {e}")

# try:
#     print(no)  
# except NameError as e:
#     print(f"NameError: {e}")


# 2 Возьмите код #1 с Classroom и создайте для него try... except... Создайте несколько except выражений для разных типов ошибок.

# at = 10 in = 15 wo = 20

# for e in range(-at, at): 
# print(wo / e) if at > '5': 
# print("at > 5)
# спросить как надо сделать

# 3 Перенесите к себе код #2 с Classroom и исправьте все ошибки, сделайте так чтобы работал.
#  Если не знаете как исправить ошибку создайте для неё except выражение.

# lst = [] 
# for i in range(10):
#     i = input("Введите число: ")  
#     lst.append(i)

# a = list(reversed(lst))
# sls_obj = slice(0,8) 
# print(a[sls_obj])



# 4 Перенесите к себе код #3 с Classroom и исправьте все ошибки, сделайте так чтобы код работал. 
# Если не знаете как исправить ошибку создайте для неё except выражение.
# a = 5 
# b = 1 
# numbers = [] 
# while b <= a: 
#     numbers.append(b)
#     b += 1
# print(numbers)


#1 Дан словарь в котором ключи должны быть только строковыми объектами,
#  но может встретиться Int, как в качестве ключа, но ваша проверка только проверяет на строку и поэтому у вас выходит баг, 
# ваша задача обработать исключением ошибку TypeError
#    Пример:
# dict_ = {'name': 'john', 'lastname': 'Snow', 12: 'age'}
# for x in dict_.keys():
# x + 'abc'
# Запустить код
# Обработайте исключение

# dict_ = {'name': 'john', 'lastname': 'Snow', 12: 'age'}
# for x in dict_.keys():
#     try:
#         if not isinstance(x, str):
#             raise TypeError(f"Ключ {x}")
#         print(x + 'abc')
#     except TypeError as e:
#         print(f"Ошибка: {e}")