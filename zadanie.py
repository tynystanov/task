# Есть Помидор со следующими характеристиками: 
# 1. Индекс
# 2. Стадия зрелости(стадии: Отсутствует, Цветение, Зеленый, Красный)

# Помидор может: 
# 1. Расти (переходить на следующую стадию созревания)
# 2. Предоставлять информацию о своей зрелости

# Есть Куст с помидорами, который: 
# 1. Содержит список томатов, которые на ней растут

# И может: 
# 1. Расти вместе с томатами
# 2. Предоставлять информацию о зрелости всех томатов
# 3. Предоставлять урожай

# И также есть Садовник, который имеет: 
# 1. Имя
# 2. Растение, за которым он ухаживает

# И может: 
# 1. Ухаживать за растением
# 2. Собирать с него урожай

# ++++++++++++++++Пример++++++++++++++++++

# Класс Tomato:
# 1. Создайте класс Tomato
# 2. Создайте статическое свойство states, которое будет содержать все стадии созревания помидора
# 3. Создайте метод __init__(), внутри которого будут определены два динамических protected свойства: 1) _index - передается параметром и 2) _state - принимает первое значение из словаря states
# 4. Создайте метод grow(), который будет переводить томат на следующую стадию созревания
# 5. Создайте метод is_ripe(), который будет проверять, что томат созрел (достиг последней стадии созревания)

# Класс TomatoBush
# 1. Создайте класс TomatoBush
# 2. Определите метод __init__(), 
# который будет принимать в качестве параметра количество томатов и на его основе будет создавать список объектов класса Tomato. 
# Данный список будет храниться внутри динамического свойства tomatoes.
# 3. Создайте метод grow_all(), который будет переводить все объекты из списка томатов на следующий этап созревания
# 4. Создайте метод all_are_ripe(), который будет возвращать True, если все томаты из списка стали спелыми
# 5. Создайте метод give_away_all(), который будет чистить список томатов после сбора урожая

# Класс Gardener
# 1. Создайте класс Gardener
# 2. Создайте метод __init__(), внутри которого будут определены два динамических свойства: 
# 1) name - передается параметром, является публичным и 2) _plant - принимает объект класса Tomato, является protected
# 3. Создайте метод work(), который заставляет садовника работать, что позволяет растению становиться более зрелым
# 4. Создайте метод harvest(), который проверяет, все ли плоды созрели. Если все - садовник собирает урожай.
#  Если нет - метод печатает предупреждение.
# 5. Создайте статический метод knowledge_base(), который выведет в консоль справку по садоводству.

# Тесты:
# 1. Вызовите справку по садоводству
# 2. Создайте объекты классов TomatoBush и Gardener
# 3. Используя объект класса Gardener, поухаживайте за кустом с помидорами
# 4. Попробуйте собрать урожай
# 5. Если томаты еще не дозрели, продолжайте ухаживать за ними
# 6. Соберите урожай

# class Tomato:
#     states = {0:"Отсутствует", 1:"Цветение", 2: "Зеленый", 3:"Красный"}
#     def __init__(self, index):
#         self._index = index
#         self._state = 0
#     def grow(self):
#         if self._state < max(Tomato.states.keys()):
#             self._state += 1
#         print(f"Томат {self._index} сейчас {Tomato.states[self._state]}.")
#     def is_ripe(self):
#         return self._state == max(Tomato.states.keys())
# class TomatoBush:
#     def __init__(self,kolichestvo):
#         self.kolichestvo = kolichestvo
#         self.tomatoes = [Tomato(index=i + 1) for i in range(kolichestvo)]
#     def grow_all(self):
#         for Tomato in self.tomatoes:
#             Tomato.grow() 
#     def all_are_ripe(self):
#         return all(Tomato.is_ripe() for Tomato in self.tomatoes)
#     def give_away_all(self):
#         self.tomatoes.clear()
#         print("Все томаты были собраны!")
#     def is_ripe(self):
#         return any(Tomato.is_ripe() for Tomato in self.tomatoes)
#     def info(self):
#         return "\n".join([Tomato.info() for Tomato in self.tomatoes])
# class Gardener:
#     def __init__(self, name,plant):
#         self.name = name
#         self._plant = plant
#     def work(self):
#         print(f"{self.name} ухаживает за растением...")
#         self._plant.grow_all()
#     def harvest(self):
#         if isinstance(self._plant, TomatoBush):
#             if self._plant.all_are_ripe():
#                 self._plant.give_away_all()
#                 print(f"{self.name} собрал урожай!")
#             else:
#                 print(f"{self.name} не может собрать урожай: не все помидоры созрели.")
#         elif isinstance(self._plant, Tomato):
#             if self._plant.is_ripe():
#                 print(f"{self.name} собрал один зрелый томат!")
#             else:
#                 print(f"{self.name} не может собрать урожай: помидор не созрел.")
#     @staticmethod
#     def knowledge_base():
#         print("Справка по садоводству:")
#         print("1. Вызовите справку по садоводству")
#         print("2. Создайте объекты классов TomatoBush и Gardener")
#         print("3. Используя объект класса Gardener, поухаживайте за кустом с помидорами")
#         print("4. Попробуйте собрать урожай")
#         print("5. Если томаты еще не дозрели, продолжайте ухаживать за ними")
#         print("6. Когда томаты покраснеют, можно собирать урожай")

# Gardener.knowledge_base()

# bush = TomatoBush(3)
# gardener = Gardener("Ваня", bush)
# for day in range(5):
#     print(f"\nДень {day + 1}:")
#     gardener.work()
#     gardener.harvest()




# Разработайте программу по следующему описанию.

# В некой игре-стратегии есть солдаты и герои. 
# У всех есть свойство, содержащее уникальный номер объекта, и свойство, в котором хранится принадлежность команде. 
# У солдат есть метод "иду за героем", который в качестве аргумента принимает объект типа "герой". 
# У героев есть метод увеличения собственного уровня.

# В основной ветке программы создается по одному герою для каждой команды. 
# В цикле генерируются объекты-солдаты. Их принадлежность команде определяется случайно. 
# Солдаты разных команд добавляются в разные списки.

# Измеряется длина списков солдат противоборствующих команд и выводится на экран. 
# У героя, принадлежащего команде с более длинным списком, поднимается уровень.

# ﻿Отправьте одного из солдат первого героя следовать за ним. Выведите на экран идентификационные номера этих двух юнитов.

# import random
# class Unit:
#    _id_number = 1
#    def __init__(self, team):
#       self.id = Unit._id_number
#       Unit._id_number += 1
#       self.team = team
# class Soldier(Unit):
#    def follow_hero(self, hero):
#       self.hero = hero
#       print(f"Солдат {self.id} из команды {self.team} следует за героем {hero.id} из команды {hero.team}.")

# class Hero(Unit):
#     def __init__(self, team):
#         super().__init__(team)
#         self.level = 1   
#     def level_up(self):
#         self.level += 1
#         print(f"Герой {self.id} из команды {self.team} повышает уровень до {self.level}")

# if __name__ == "__main__":
#     hero_black = Hero("black")
#     hero_white = Hero("white")
#     black_soldiers = []
#     white_soldiers = []
#     num_soldiers = 10

#     for i in range (num_soldiers):
#         team = random.choice(["black", "white"])
#         soldier = Soldier(team)
#         if team == "black":
#             black_soldiers.append(soldier)
#         else:
#             white_soldiers.append(soldier)
        
#     if len(black_soldiers)>len(white_soldiers):
#         hero_black.level_up()
#     elif len(white_soldiers)>len(black_soldiers):
#         hero_white.level_up()
#     else:
#         print("Численность равна")
    
#     if black_soldiers:
#         black_soldiers[0].follow_hero(hero_black)
#         print(f"ID Героя: {hero_black.id}, ID Солдата: {black_soldiers[0].id}")
#     else:
#         print("Нет солдат у красной команды для следования за героем.")
    
#     print(f"{len(black_soldiers)}")
#     print(f"{len(white_soldiers)}")
    


# Human

# Есть Человек, характеристиками которого являются:

#     Имя
#     Возраст
#     Наличие денег
#     Наличие собственного жилья

# Человек может:

#     Предоставить информацию о себе
#     Заработать деньги
#     Купить дом

# Также же есть Дом, к свойствам которого относятся:

#     Площадь
#     Стоимость

# Для Дома можно:

#     Применить скидку на покупку

# Также есть Небольшой Типовой Дом, обязательной площадью 40м2.

# пример:

# Класс Human

#     Создайте класс Human.
#     Определите для него два статических поля: default_name и default_age.
#     Создайте метод init(), который помимо self принимает еще два параметра: name и age. 
# Для этих параметров задайте значения по умолчанию, используя свойства default_name и default_age. 
# В методе init() определите четыре свойства: Публичные - name и age. Приватные - money и house.
#     Реализуйте справочный метод info(), который будет выводить поля name, age, house и money.
#     Реализуйте справочный статический метод default_info(), который будет выводить статические поля default_name и default_age.
#     Реализуйте приватный метод make_deal(), который будет отвечать за техническую реализацию покупки дома: 
# уменьшать количество денег на счету и присваивать ссылку на только что купленный дом. 
# В качестве аргументов данный метод принимает объект дома и его цену.
#     Реализуйте метод earn_money(), увеличивающий значение свойства money.
#     Реализуйте метод buy_house(), который будет проверять, 
# что у человека достаточно денег для покупки, и совершать сделку. Если денег слишком мало

#     нужно вывести предупреждение в консоль. Параметры метода: ссылка на дом и размер скидки

# class Human:
#     default_name = "Marlen"
#     default_age = 37
#     def __init__(self, name, age, money, house):
#         self.name = Human.default_name
#         self.age= Human.default_age
#         self._money = money
#         self._house = house
#     def info(self):
#         return f"Имя {self.name}, возраст {self.age}, Деньги {self._money}, Дом {self._house}"
#     def default_info(self):
#         return f"Default Name: {Human.default_name}, Default Age: {Human.default_age}"
#     def _make_deal(self, house, price):
#         if self._money >= price:
#             self._money -= price 
#             self._house = house  
#             print(f"Покупка дома {house} успешно завершена!")
#         else:
#             print("Недостаточно денег для покупки дома.")

#     def earn_money(self,amount =1 ):
#         self._money += amount
#         print(f"Текущее количество денег: {self._money}")

#     def buy_house(self, house, discount=0):
#         price = house.price 
#         if discount > 0:
#             price -= discount 
#         if self._money >= price:
#             self._make_deal(house,price)
#             print("достаточно денег купить дом")
#         else:
#             print("не достаточно денег")
# class House:
#     def __init__(self, area, price):
#         self.area = area  
#         self.price = price 
    
#     def add_discount(self, discount):
#         self.price -= discount  

#     def __str__(self):
#         return f" {self.area} м², Цена: {self.price}"

# class Type_House(House):
#     def __init__(self,price):
#         super().__init__(area=40, price=price)


# human = Human("Marlen", 37,2000,house=0 )
# print(human.info())

# human.earn_money(1500)

# house = House(area=65, price=5000)

# room = Type_House(price=3000)

# house.add_discount(1000)

# human.buy_house(house, discount=0)
# print(human.info())


# human.buy_house(room, discount=1000)
# print(human.info())
        




    
        
        




    
