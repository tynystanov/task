# def main(number):
#     print(number)
#     if number == 0:
#         return number
#     else:
#         main(number+1)
# main(-20)



# lambda - Аннониманая функция. Она может принимать любое количество аргументов, но возвращает только одно выражение. Служит для легких манипуляций где используется одно выражение.


# def add(x,y):
#     return x+y
# print(add(5,5))


# add = lambda x,y : x+y
# print(add(5,5))

# print((lambda x,y,z : x+z+y)(5,5,5))

# speed = lambda km,time :f"скорость равно {km/time} км/ч"
# print(speed(100,2))

# Декораторы в питоне - это функции которые принимают другую функцию и добавляют к ней функционал.


# def say(a):
#     def fun(): #определяем вложенную функцию 
#         print("я вывод  до ")
#         a() # вызов оригинальной функции
#         print("я после")
#     return fun
# @say
# def ta_samaya_a():
#     print("я та самая а, которая там внутри оригинальная")

# ta_samaya_a()


# def glavnaya(ssilka_na_funkc):
#     def vlojennaya():
#         print("я главная функция")
#         ssilka_na_funkc()
#         print("я главная функция 2")
#     return vlojennaya
# @glavnaya
# def ta_samaya_ssilka():
#     print("я та самая а, которая там внутри оригинальная")
# ta_samaya_ssilka()


# def glavnaya(ssilka_na_funkc):
#     def vlojennaya():
#         print(1)
#         ssilka_na_funkc()
#         print(2)
#         ssilka_na_funkc()
#     return vlojennaya
# @glavnaya
# def ta_samaya_ssilka():
#     print("a")
# ta_samaya_ssilka()


# import time
# import datetime

# def glavnaya(ssilka_na_funkc):
#     def vlojennaya():
#         for i in range(10):
#             time.sleep(3)
#             print(datetime.datetime.now())
#             ssilka_na_funkc()
#     return vlojennaya
# @glavnaya
# def ta_samaya_ssilka():
#     print("a")
# ta_samaya_ssilka()


# def a(x):
#     print(x)
#     if x == 0:
#         return x
#     else:
#         a(x-1)
# a(5)

# def a(x):
#     print(x)
#     if x == 0:
#         return x
#     else:
#         return a(x+1)
# print(a(2))



# 1.Написать lambda которая принимает 3 параметра и умножает все параметры между собой. 
# Функция должна вернуть строку: "Объём бассейна " и значение которое получилось.

# add = lambda x,y,z: x*y*z
# result = add(5,5,5)
# print(f"Объём бассейна {result}")

# print((lambda x,y,z: f"Объём бассейна {x*y*z}")(5,5,5))




# 2.Написать lambda которая получает сколько дней ПРОШЛО с нового года как параметр 
# и говорит пользователю сколько дней ОСТАЛОСЬ до нового года.

# days_left = lambda years_days, ostatok_days: years_days - ostatok_days
# ostatok_days = int(input("сколько дней ОСТАЛОСЬ до нового года:  "))
# years_days = 365
# pass_days = days_left(years_days,ostatok_days)
# print(pass_days)



# 3.Напишите программу которая выводит только нечётные числа с помощью рекурсии.

# def main(nechet):
#     if nechet > 0:
#         if nechet % 2 !=0:
#             print(nechet)
#         main(nechet -1)
# main(10)

# 4.Напишите функцию которая принимает SET и рекурсивно удаляет оттуда по одному элементу при запуске.

# def remove_set(a):
#     if len(a) == 0:
#         return
#     a.pop()
#     print(a)
#     remove_set(a)
# numbers = {1,2,3,4,5,6,7,8,8,8,5,3,44,33,23,2,23,234,2,3,}
# remove_set(numbers)
   
    



# 5. Напишите функцию которая генерирует 100 рандомных чисел в диапазоне от 10 до 50 и возвращает их в листе. 
# Напишите ДЕКОРАТОР для этой функции которая удалит все дубликаты в первой функции и вернёт всё так же лист.

# import random
# def generat_random():
#     random_numbers = [random.randint(10, 50) for _ in range(100)]
#     return random_numbers
# reluslt = generat_random()
# set_kod = list(set(reluslt))
# print(set_kod)




# 6. Напишите функцию которая спрашивает у пользователя login и password. 
# Напишите декоратор который шифрует эти данные и возвращает вам зашифрованные данные. 
# (Можете воспользоваться функцией ord и char, можете загуглить...)

# 1 вариант без декоратора
# a = input("введите login:  " )
# b = input("введите passworld:  " )
# login_cod = {ord(c) for c in a}
# passworld_cod ={ord(c) for c in b}
# print(login_cod)
# print(passworld_cod)
# login_char = {chr(c) for c in login_cod}
# passworld_char = {chr(c) for c in passworld_cod}
# print(login_char)
# print(passworld_char)



# 2 вариант с декоратором

# def get_cod(login_cod, passworld_cod):
#     login_cod = [ord(c) for c in login]
#     passworld_cod = [ord(c) for c in password]
#     login_char = [chr(c) for c in login_cod]
#     passworld_char = [chr(c) for c in passworld_cod]
#     return f"Зашифрованный логин: {login_cod}, Зашифрованный пароль: {passworld_cod},Зашифрованный логин: {login_char}, Зашифрованный пароль: {passworld_char}"
# login = input("Введите логин: ")
# password = input("Введите пароль: ")

# result = get_cod(login, password)
# print(result)




# 7. Создайте lambda функцию которая принимает одно число и возвращает это число умноженное на 1.185. Вам дан список 
# [1745345,98726,439872634,7312,64872,123687126,9312,4124,231,3123,34,3453] пройдите по списку и примените функцию к каждому числу.

# number = [1745345,98726,439872634,7312,64872,123687126,9312,4124,231,3123,34,3453]

# # result = list(map(lambda x :x * 1.185,number))
# # print(result)

# a = lambda x :x * 1.185
# result = list(map(a,number))
# print(result)
