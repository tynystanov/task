# 1)Student
# Создайте класс Student, конструктор которого имеет параметры name, lastname,

# department, year_of_entrance. Добавьте метод get_student_info, который

# возвращает имя, фамилию, год поступления и факультет в

# отформатированном виде: “Вася Иванов поступил в 2017 г. на факультет:

# Программирование.”

# class Student:
#     def __init__ (self, name, lastname, year_of_entrance:int, department):
#         self.name = name
#         self.lastname = lastname
#         self.department = department
#         self.year_of_entrance = year_of_entrance
#     def get_student_info(self):
#         return f" {self.name} {self.lastname} поступил {self.year_of_entrance} на факультет {self.department}"
     
# student1 = Student("Вася","Иванов",2017,"Программирование")
# print(student1.get_student_info())




# 2)Создайте класс Soda (для определения типа газированной воды), принимающий 1 аргумент при инициализации 
# (отвечающий за добавку к выбираемому лимонаду). 
# В этом классе реализуйте метод show_my_drink(), 
# выводящий на печать «Газировка и {ДОБАВКА}» в случае наличия добавки, а иначе отобразится следующая фраза: «Обычная газировка».


# class Soda:
#     def __init__(self, Добавка = None):
#         if isinstance(Добавка, str):
#             self.Добавка = Добавка
#         else:
#             self.Добавка = None
#     def show_my_drink(self):
#         if self.Добавка:
#             print(f"Газировка и {self.Добавка}")
#         else:
#             print("Обычная газировка")

# drink = Soda("Мята")
# drink.show_my_drink()
# drink1= Soda()
# drink1.show_my_drink()




# Создайте класс Car. Пропишите в конструкторе параметры make, model, year,

# odometer, fuel. Пусть у показателя odometer будет первоначальное значение 0,

# а у fuel 70. Добавьте метод drive, который будет принимать расстояние в км. В

# самом начале проверьте, хватит ли вам бензина из расчета того, что машина

# расходует 10 л / 100 км (1л - 10 км) . Если его хватит на введенное расстояние,

# то пусть этот метод добавляет эти километры к значению одометра, но не

# напрямую, а с помощью add_distance. Помимо этого

# пусть метод drive также отнимет потраченное количество бензина с помощью

# subtract_fuel, затем пусть распечатает на экран “Let’s

# drive!”. Если же бензина не хватит, то распечатайте “Need more fuel, please, fill

# more!”

# class Car:
#     def __init__(self, make, model, year):
#         self.make = make
#         self.model = model
#         self.year = year
#         self.odometer = 0
#         self.fuel = 75
#     def add_distance(self, km):
#         self.odometer += km
#     def subtract_fuel(self, liters):
#         self.fuel -= liters
#     def drive(self, distance):
#         fuel_needed = distance / 10 
#         if self.fuel >= fuel_needed:
#             self.add_distance(distance)
#             self.subtract_fuel(fuel_needed)
#             print("Lets drive!")
#         else:
#             print("Need more fuel, please, fill more!")
#     def __str__(self):
#         return f"{self.make} {self.model} {self.year} >>> пробег: {self.odometer} км, топливо: {self.fuel:.1f} л"

# car1 = Car("Mers", "Maybach", 2023)
# car1.drive(120)
# print(car1)
# car2 = Car("Volga", "DP" , 2015)
# car2.drive(800)
# print(car2)

# А, [8/4/25 20:16]
# 1)Student
# Создайте класс Student, конструктор которого имеет параметры name, lastname,

# department, year_of_entrance. Добавьте метод get_student_info, который

# возвращает имя, фамилию, год поступления и факультет в

# отформатированном виде: “Вася Иванов поступил в 2017 г. на факультет:

# Программирование.”


# class Student:
#     def __init__(self, name, lastname, department, year_of_entrance):
#        self.name = name
#        self.lastname = lastname
#        self.department = department
#        self.year_of_entrance = year_of_entrance

#     def get_info(self):
#         return f"{self.name} {self.lastname} поступил в {self.year_of_entrance} г. на факультет: {self.department}"
    
# a = Student("Вася", "Иванов", "Программирование", 2017)
# print(a.get_info())



# А, [8/4/25 20:16]
# 2)Создайте класс Soda (для определения типа газированной воды), принимающий 1 аргумент при инициализации (отвечающий за добавку к выбираемому лимонаду). 
# В этом классе реализуйте метод show_my_drink(), выводящий на печать «Газировка и {ДОБАВКА}» в случае наличия добавки, а иначе отобразится следующая фраза: «Обычная газировка».


# class Soda:
#     def __init__(self, add):
#         self.add = add

#     def show_my_drink(self,names_of_drinks=list):
#         if self.add in names_of_drinks:
#             return f"Газировка с добавкой : {self.add}"
#         else:
#             return "Обычная газировка"


# a = Soda("лимон")
# print(a.show_my_drink(["лимон", "вишня", "апельсин"]))
# b  = Soda("вишня")
# print(b.show_my_drink(["лимон", "апельсин"]))





# А, [8/4/25 20:17]
# Создайте класс Car. Пропишите в конструкторе параметры make, model, year,

# odometer, fuel. Пусть у показателя odometer будет первоначальное значение 0,

# а у fuel 70.
#  Добавьте метод drive, который будет принимать расстояние в км. В

# самом начале проверьте, хватит ли вам бензина из расчета того, что машина

# расходует 10 л / 100 км (1л - 10 км) .

#  Если его хватит на введенное расстояние,

# то пусть этот метод добавляет эти километры к значению одометра, но не

# напрямую, а с помощью add_distance. Помимо этого

# пусть метод drive также отнимет потраченное количество бензина с помощью

# subtract_fuel, затем пусть распечатает на экран “Let’s

# drive!”. Если же бензина не хватит, то распечатайте “Need more fuel, please, fill

# more!”


# class Car:
#     def __init__(self, make, model, year,):
#         self.make = make
#         self.model = model
#         self.year = year
#         self.odometer = 0
#         self.fuel = 70

#     def add_distance(self, distance):
#         self.odometer += distance

#     def subtract_fuel(self, fuel_used):
#         self.fuel -= fuel_used

#     def drive(self, distance):
#         fuel_needed = distance / 10
#         if fuel_needed <= self.fuel:
#             self.add_distance(distance)
#             self.subtract_fuel(fuel_needed)
#             print("Let's drive!")
#         else:
#             print("Need more fuel, please, fill more!")
#     def __str__(self):
#         return f"{self.year} {self.make} {self.model} - Odometer: {self.odometer} km, Fuel: {self.fuel} liters"
        

# car = Car("Toyota", "Camry", 2020)
# car.drive(100)
# print(f"Odometer: {car.odometer} km")
# print(f"Fuel: {car.fuel} liters")
# car.drive(1000)
# print(car)
# car.drive(800)


# А, [8/4/25 20:16]
# 1)Student
# Создайте класс Student, конструктор которого имеет параметры name, lastname,

# department, year_of_entrance. Добавьте метод get_student_info, который

# возвращает имя, фамилию, год поступления и факультет в

# отформатированном виде: “Вася Иванов поступил в 2017 г. на факультет:

# Программирование.”

# А, [8/4/25 20:17]
# Создайте класс Car. Пропишите в конструкторе параметры make, model, year,

# odometer, fuel. Пусть у показателя odometer будет первоначальное значение 0,

# а у fuel 70. Добавьте метод drive, который будет принимать расстояние в км. В

# самом начале проверьте, хватит ли вам бензина из расчета того, что машина

# расходует 10 л / 100 км (1л - 10 км) . Если его хватит на введенное расстояние,

# то пусть этот метод добавляет эти километры к значению одометра, но не

# напрямую, а с помощью add_distance. Помимо этого

# пусть метод drive также отнимет потраченное количество бензина с помощью

# subtract_fuel, затем пусть распечатает на экран “Let’s

# drive!”. Если же бензина не хватит, то распечатайте “Need more fuel, please, fill

# more!”

# А, [11/4/25 21:49]
# Задача 1: Класс "Прямоугольник"

# Создайте класс Rectangle, который инкапсулирует данные о длине и ширине прямоугольника.Н апишите методы для установки и получения значений этих свойств, а также метод для вычисления периметра и площади.

# class Rectangle:
#     def __init__(self, length, width):
#         self.__length = length
#         self.__width = width

  

#     @property
#     def length(self):
#         return self.__length
    

#     @length.setter
#     def length(self, new_length):
#         if new_length > 0:
#             self.__length = new_length
#         else:
#             print("Length must be positive.")

#     @property
#     def width(self):
#         return self.__width
    
#     @width.setter
#     def width(self, new_width):
#         if new_width > 0:
#             self.__width = new_width
#         else:
#             print("Width must be positive.")


#     def perimeter(self):
#         return 2 * (self.__length + self.__width)
    
#     def area(self):
#         return self.__length * self.__width


# a = Rectangle(5, 10)
# print(a.perimeter())  # Output: 30
# print(a.area())  # Output: 50
# a.length = 7
# print(a.perimeter())  # Output: 34
# print(a.area())  # Output: 70







# Задача 2: Класс "Круг"

# Создайте класс Circle, который будет инкапсулировать радиус круга. Напишите публичные методы для установки и получения радиуса, а также метод для вычисления площади и длины окружности.
# import math
# from math import pi
# class Circle:
#     def __init__(self, radius):
#         self.__radius = radius

#     @property
#     def radius(self):
#         return self.__radius
    
#     @radius.setter
#     def radius(self, new_radius):
#         if new_radius > 0:
#             self.__radius = new_radius
#         else:
#             print("Radius must be positive.")

#     def area(self):
#         return pi * self.__radius ** 2
    
#     def circumference(self):
#         return 2 * pi * self.__radius
# a = Circle(5)
# print(a.area())  # Output: 78.53981633974483
# print(a.circumference())  # Output: 31.41592653589793





# Задача 3: Класс "Счёт"

# Создайте класс BankAccount, который инкапсулирует баланс счета. Напишите методы:

#     Для пополнения счета (с проверкой, что сумма больше нуля).
#     Для снятия средств (с проверкой, чтобы баланс не становился отрицательным).
#     Для получения текущего баланса.



# class BankAccount():
#     def __init__(self,balance):
#         self.__balance = balance
#     def popolnenie(self,money):
#         if self.__balance >=0:
#             self.__balance += money
#             return f"Ваш баланс пополнен на {money} сомов, ваш баланс составляет {self.__balance} сомов"
#         else:
#             return "Ваш баланс не может быть отрицательным"
        
#     def snatie(self,money):
#         if self.__balance >= money:
#             self.__balance -= money
#             return f"Ваш баланс снижен на {money} сомов, ваш баланс составляет {self.__balance} сомов"
#         else:
#             return "Недостаточно средств на счете"
    
#     def tekushiy_balance(self):
#         return f"Ваш текущий баланс составляет {self.__balance} сомов"
# a = BankAccount(1000)
# print(a.popolnenie(500))  # Output: Ваш баланс пополнен на 500 сомов, ваш баланс составляет 1500 сомов
# print(a.snatie(200))  # Output: Ваш баланс снижен на 200 сомов, ваш баланс составляет 1300 сомов
# print(a.tekushiy_balance())  # Output: Ваш текущий баланс составляет 1300 сомов

# b = BankAccount(500)
# c = BankAccount(-100)
    




# Задача 4: Ограничение доступа к возрасту

# Создайте класс Person, который инкапсулирует возраст человека. Напишите метод для установки возраста, который будет проверять, что возраст находится в допустимом диапазоне (например, от 0 до 150 лет).

# class Person:
#     def __init__(self,age):
#         self.__age = age

#     @property
#     def age(self):
#         return self.__age
#     @age.setter
#     def age(self, new_age):
#         if 0 <= new_age <= 150:
#             self.__age = new_age
#         else:
#             print("Age must be between 0 and 150.")

# a = Person(25)
# print(a.age)  # Output: 25
# a.age = 30
# print(a.age)  # Output: 30
# a.age = 200  # Output: Age must be between 0 and 150.
# print(a.age)  # Output: 30





# Задача 5: Класс "Книга"

# Создайте класс Book, который инкапсулирует информацию о книге (название, автор, год издания). Реализуйте методы для установки и получения значений этих свойств.

# class Book:
#     def __init__(self,title, author, year):
#         self.__title = title
#         self.__author = author
#         self.__year = year
#     @property
#     def title(self):
#         return self.__title
#     @title.setter
#     def title(self, new_title):
#         self.__title = new_title
#     @property
#     def author(self):
#         return self.__author
#     @author.setter
#     def author(self, new_author):
#         self.__author = new_author
#     @property
#     def year(self):
#         return self.__year
#     @year.setter
#     def year(self, new_year):
#         self.__year = new_year

#     def __str__(self):
#         return f"Title: {self.__title}, Author: {self.__author}, Year: {self.__year}"
# a = Book("1984", "George Orwell", 1949)
# print(a)  # Output: Title: 1984, Author: George Orwell, Year: 1949


# Создайте класс Account, 
# который инкапсулирует баланс и логирует все изменения на счете. 
# Метод должен сохранять историю транзакций (например, пополнение или снятие средств), а также возвращать этот лог.

# class Account():
#     def __init__(self,balance):
#         self.__balance = balance
#     def popolnenie(self,money):
#         if self.__balance >=0:
#             self.__balance += money
#             return f"Ваш баланс пополнен на {money} сомов, ваш баланс составляет {self.__balance} сомов"
#         else:
#             return "Ваш баланс не может быть отрицательным"
        
#     def snatie(self,money):
#         if self.__balance >= money:
#             self.__balance -= money
#             return f"Ваш баланс снижен на {money} сомов, ваш баланс составляет {self.__balance} сомов"
#         else:
#             return "Недостаточно средств на счете"
    
#     def tekushiy_balance(self):
#         return f"Ваш текущий баланс составляет {self.__balance} сомов"
# a = BankAccount(1000)
# print(a.popolnenie(500))  # Output: Ваш баланс пополнен на 500 сомов, ваш баланс составляет 1500 сомов
# print(a.snatie(200))  # Output: Ваш баланс снижен на 200 сомов, ваш баланс составляет 1300 сомов
# print(a.tekushiy_balance())  # Output: Ваш текущий баланс составляет 1300 сомов





# Задача 7: Класс "Контроллер температуры"

# Создайте класс Temperature, который инкапсулирует текущую температуру. 
# Реализуйте методы для установки температуры в градусах Цельсия и Фаренгейта, 
# а также метод для получения температуры в обеих шкалах.

# class Temperature:
#     def __init__(self, now_temperature=0.0):
#         self.__temperature = now_temperature 

#     def set_celsius(self, celsius):
#         self.__temperature = celsius

#     def set_fahrenheit(self, fahrenheit):
#         self.__temperature = (fahrenheit - 32) * 5 / 9

#     def get_temperature(self):
#         fahrenheit = self.__temperature * 9 / 5 + 32
#         return {'celsius': round(self.__temperature, 2),'fahrenheit': round(fahrenheit, 2)}       

# temp = Temperature()
# temp.set_celsius(50)
# print(temp.get_temperature()) 
# temp.set_fahrenheit(40)
# print(temp.get_temperature())



# Задача 8: Класс "Студент"
# Создайте класс Student, который инкапсулирует данные студента (имя, возраст, оценка). Напишите методы для:

#     Установки данных студента.
#     Получения данных студента.
#     Вычисления средней оценки студента (если есть несколько оценок).

# class Student:
#     def __init__(self, name , age, point):
#         self.__name = name
#         self.__age = age
#         self.__point = point
#     @property
#     def name(self):
#         return self.__name
#     name.setter
#     def name(self,new_name):
#         self.__name = new_name
#     @property
#     def age(self):
#         return self.__age
#     age.setter
#     def age(self,new_age):
#         self.__age = new_age
#     @property
#     def point(self):
#         return self.__point
#     point.setter
#     def point(self,new_point):
#         self.__point = new_point

#     def __str__(self):
#         return f"Name: {self.__name}, Age: {self.__age}, Point: {self.__point}"
#     def srednaya_ocenka(self):
#         if type(self.__point) == list:
#             return sum(self.__point) / len(self.__point)
#         else:
#             return self.__point
    
# a = Student("John", 25, [2,4,6,8,9,5])
# print(a)  # Output: Name: John, Age: 25, Point: [5, 4, 3, 2]
# print(a.srednaya_ocenka())  # Output: 3.5
     


        



