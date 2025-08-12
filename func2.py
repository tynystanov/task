# def name(*names):
#     return f"Hello {names}"

# print(name("arkadii","elhan",'timur'))


# def info(name,lang = "python"):
#     return f"Hello {name}, you are learning {lang}"
# print(info("arkadii"))

# def info(*args,**kwargs):
#     return args,kwargs
# print(info("arkadii","elhan","timur",name = "python",surname = "java"))


# def info(**kwargs):
#     infores = ''
#     for k,v in kwargs.items():
#         infores += f"{k} : {v}\n"
#     return infores
# print(info(name = "arkadii",surname = "merisov",age = 31))


# def info(**kwargs):
 
#     for k,v in kwargs.items():
#         return f"{k} : {v}"
# print(info(name = "arkadii",surname = "merisov",age = 31))


# def game(team,**players):
#     names = []
#     if team == "barca" or team =='real':
#         for k,v in players.items():
#             if v =='нападающий' or v == 'полузащитник':
#                 names.append(k)
                
#         return names
#     else:
#         return "нет такой команды"
# team1 = game("barca",arkadii = "нападающий",elhan = "защитник",timur = "полузащитник")
# team2 = game("real",ali = "вратарь",zarima = "полузащитник",timur = "нападающий")
# team3 = game("real22",ali = "вратарь",zarima = "полузащитник",timur = "нападающий")
# print(team1)
# print(team3)


# def get_name(mobile_operator,**users):
#     black_list = []
#     if mobile_operator == "O!" or mobile_operator == "Megacom":
#         for k,v in users.items():
#            if v.endswith("999777") or v.endswith("8888555"):
#                black_list.append(k)
              
#         return black_list
#     else:
#         return "нет такого оператора"

# users1 = get_name("O!",arkadii = "0557727",elhan = "055555",timur = "070999777")
# users2 = get_name("Megacom",ali = "070777",zarima = "070555",timur = "070777")
# users3 = get_name("Megacom",ali = "070777",zarima = "070555",timur = "070777")
# print(users1)


#     # Создайте 4 функции: add(), substract(), multiply(), divide() которые будут принимать по 2 аргумента и возвращать результат: сложения, вычитания, умножения и деления.
# def add(a,b):
#     return a+b
# def substract(a,b):
#     return a-b
# def multiply(a,b):
#     return a*b
# def divide(a,b):
#     return a/b
# def result():
#     add(5,5)
#     substract(5,5)
#     multiply(5,5)
#     divide(5,5)
#     return add(5,5),substract(5,5),multiply(5,5),divide(5,5)
# print(result())

    # Написать Функцию которая принимает предложение как аргумент, считает количество букв и возвращает сколько символов он ввёл. НЕ ИСПОЛЬЗОВАТЬ функцию len()


# def count_letter(sentence:str):
#     count = 0
#     for i in sentence:
#         count += 1
#     return f"длина предложения равна: {count}"
# print(count_letter("hello world"))




    # Напишите функцию которая принимает 2 Dictionary и добавляет втрорую Dictionary к первой.


# def add_dict(dict1:dict,dict2:dict):
#     dict1.update(dict2)
#     return dict1
# print(add_dict({"name":"arkadii","surname":"merisov"},{"age":31,"city":"bishkek"}))


    # Напишите функцию которая спрашивает у вас чтобы вы хотели заказать покушать и выпить. А затем записывает это всё в файл на рабочем столе menu.txt

# def menu(file_name:str,food:str,drink:str,amount:int):
#     with open(f'{file_name}.txt',mode='w',encoding='utf-8') as f:
#         f.write(f"Вы заказали {food} и {drink} {amount} \n")
#         return "ваш заказ принят"
# # print(menu("menu","пицца","кола"))
# # print(menu("menu","лагман","чай"))
# print(menu("menu","шашлык","коньяк",1))


# def menu(file_name:str):
#     with open(f'{file_name}.txt',mode='a',encoding='utf-8') as f:

#         f.write(input("введите что хотите заказать....")+"\t")
#         f.write(input("введите что хотите выпить....")+"\n")
#         return "ваш заказ принят"

# print(menu("menu2"))


    # Создайте функцию которая принимает слово и создаёт файл с таким именем в той же директории, где был запущен Ваш .py файл.

# def menu(file_name:str):
#     with open(f'{file_name}.txt',mode='a',encoding='utf-8') as f:
#         f.write(f"{file_name} название файла\n")
#         return "выполнено"
# print(menu("файл"))


    # Создайте 2 функции где одна функция вложена в другую. Главная функция должна выводить на экран текст: "Я главная функция". А вложенная функция должна выводить на экран: "Я вложенная функция."
# def main():
#     print("Я главная функция")
#     def sub():
#         print("Я вложенная функция")
#     sub()
# main()

    # Создайте функцию которая принмает тип данных dictionary, но возвращает два Tuple в одном из них все ключи, в другом только значения.


# def dict_func(slovar:dict):
#    return tuple(slovar.keys()),tuple(slovar.values())
# # print(dict_func({"name":"arkadii","surname":"merisov","age":31}))


    # Напишите программу которая определяет ПРОСТЫЕ ЧИСЛА. Простое число - это число которое делится только на себя и на 1.


    # Напишите функцию которая принимает 2 аргумента. Эти аргументы могут быть любого типа данных но функция должна Вам вернуть эти аргументы как тип данных List.

# def list_func(a,b):
#     return [a,b]
# print(list_func("arkadii","merisov"))


    # Напишите функцию которая спрашивает у пользователя число и выводит ему на экран именно столько строк самой себя как текст.

# def number_func(number:int):
#     for i in range(number):
#         print(str(number))
# number_func(10)


    # Создайте функцию которая принимает Имя пользователя и его зарплату и возвращает это строкой как: ИМЯ - ЗАРПЛАТА. Если в функции не была указана зарплата - подставьте её сами. Значение по умолчанию - 5000.

# def salary(name:str,salary:int = 5000):
#     return f"{name} - {salary}"


# print(salary("arkadii",10000))
# print(salary("elhan"))
# print(salary("timur",20000))


    # Напишите функцию которая спрашивает число N и генерирует вам List состоящий из N разных элементов.\


# def list_func(n:int):
#     return [i for i in range(n)]
# print(list_func(10))


#     Создайте функцию которая которая берёт лист делит его пополам и обе стороны разворачивает в противоположную сторону. Пример:

# Оригинальный Лист:

# list_1 = ['name', 'age', '1', '19']

# Изменённый Лист:

# list_1 = ['age', 'name', '19', '1']


# def list_func(list1:list):
#     a = len(list1)//2
#     l = list1[:a:]
#     r = list1[a::]
#     return l[::-1]+r[::-1]
# print(list_func(['name', 'age', '1', '19']))




# def list_func(list1:list):
#     a = len(list1)//2
   
#     return list1[a-1::-1] + list1[:a-1:-1]
# print(list_func(['name', 'age', '1', '19']))





# 2. Создайте функцию которая генерирует 10 чисел Фибоначчи: 

# 1,1,2,3,5,8,13,21,34,...


# def f(n):
#     f1 = 1
#     f2 = 1
#     print(f1)
#     for i in range(2,n):
#         f1,f2 = f2,f1+f2
#         print(f2)
# f(10)

# 3. Создайте функцию сложения, затем функцию вычитания двух чисел...

# Создайте 3-ю функцию которая вызывает первые 2 внутри себя.

# def add(a,b):
#     return a+b
# def substract(a,b):
#     return a-b
# def result(a,b):
#     return add(a,b),substract(a,b)
# print(result(5,5))    


# Спросите у пользователя имя файла. Создайте функцию которая создаёт файл с именем которое передал пользователь. Присвойте ИМЯ функции к переменной и вызывайте функцию через переменную.

# def file_name():
#     file_name = input("введите имя файла....")
#     with open(f'{file_name}.txt',mode='w',encoding='utf-8') as f:
#         f.write("hello world")
#         return "ok"

# a = file_name()
# print(a)




# 2. Представьте Вы работаете в Мобильной Компании и вас попросили создать генератор номеров. Создайте функцию gen_number() которая генерирует телефонный номер с кодом 0444 _ _ _ _ _ _. Номера которые вы можете генерировать могут содержать в себе только числа 145790. Пример: 0444150971 0444111777 0444457901


# import random
# def gen_number():
#     number = "0444"
#     for i in range(6):
#         number += str(random.choice([1,4,5,7,9,0]))
#     return number
# print(gen_number())