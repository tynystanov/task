# PROBLEM 0
# Из множества 
# № 1 в Google Colab - удалите число 7.

# dates_of_birth = {3,10,7,11,13,31,21,1,10,3,5,6,6}
# dates_of_birth.remove (7)
# print(dates_of_birth)


# PROBLEM 1
# Найти объекты которые есть и в SET №2 и в SET №3 из Google Colab 

# farm_1 = {"dog", "cat", "mouse", "sheep"}
# farm_2 = {"cow", "horse", "donkey", "cat", "dog"}
# print(farm_1.intersection(farm_2))


# PROBLEM 2
# В SET №3 из Google Colab найдите объекты которых нет SET №2

# farm_1 = {"dog", "cat", "mouse", "sheep"}
# farm_2 = {"cow", "horse", "donkey", "cat", "dog"}
# print(farm_2.difference(farm_1))


# PROBLEM 3
# Создайте SET из 5 элементов. Потом добавьте в SET ещё один элемент.
# А затем удалите через .pop() элемент и посмотрите что же вы удалили.

# a = {10,20,30,40,50}
# a.add("sos")
# print(a)
# a.pop()
# print(a)

# PROBLEM 000:
# Из Dictionary №1:
# Добавьте в меню 
#  'besh_barmak' который стоит  130 сом.

# Оказалось лагман слишком дешевый. Обновите цену на 135

# Ваш повар отвратительно готовит борщ, поэтому хотите удалить это блюдо.
# Удалить borsh

# menu = {'lagman': 120, 'plov': '120', 'borsh': 100}
# menu['besh_barmak'] = "130"
# print(menu)
# menu['besh_barmak'] = "135"
# print(menu)
# menu.pop('borsh')
# print(menu)

# PROBLEM 10:
# Из Dictionary №1:
# Добавьте в меню 
# напитки как ключ "drinks", 

# А список всех доступных напитков: ['Coca-Cola', 'Sprite', 'Fanta'] как его значение.

# menu = {'lagman': 120, 'plov': '120', 'borsh': 100}
# menu['drinks'] = 'Coca-Cola', 'Sprite', 'Fanta'
# print(menu)



# PROBLEM 020:
# Создайте SET который хранит в себе все методы  для работы  с  SET.

# Создайте второй SET который хранит в себе  методы  для работы  с  Dictionary которые вы сегодня узнали.

# Проверьте какие методы похожи у этих типов данные.

# a = set(["add","remove","clear","update","difference","discard","intersection","intersection_update","difference_update","pop"])
# b = set(["clear","keys","get","values","items","update","copy","pop","popitem"])
# print (a.intersection(b))


# PROBLEM 31:
# Создайте пустой словарь.

# Запустите цикл который 3 раза спросит его имя и его пароль.

# Записывайте имя пользователя как ключ, а пароль как его значение.


# a = {}

# name1 = input("Введите имя: ")
# password1 = input("Введите парол: ")
# a[name1] = password1
# name2 = input("Введите имя: ")
# password1 = input("Введите парол: ")
# a[name2] = password1
# name3 = input("Введите имя: ")
# password3 = input("Введите парол: ")
# a[name3] = password1
# print(a)

# a = {}
# for i in range(3):
#     name = input("Введите имя: ")
#     password = input("Введите парол: ")
#     a[name] = password
# print(a)

# PROBLEM 27:
# Создайте Dictionary с 5 элементами где ключи это их имена, а значение их профессия.
# С помощь цикла for пройти вывести на экран строку:
# "Здравствуйте <Имя>  Прекрасная профессия <Профессия>"

# a = {"Петя": "строитель", "Коля": "бухгалтер", "Саня": "инжинер", "Саша": "летчик" ,"Аня": "дизайнер"}
# for Имя, Профессия in a.items():
#     print(f"Здравствуйте {Имя}, Прекрасная профессия {Профессия} ")


