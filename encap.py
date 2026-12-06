# 1
# class BankAccount:
#     def __init__(self, number, balance):
#         self.number = number
#         self.__balance = balance
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#         else:
#             print('Invalid amount')
#     def withdraw(self, amount):
#         if amount > 0 and amount <= self.__balance:
#             self.__balance -= amount
#         else:
#             print('Not allowed')
#     def show_balance(self):
#         print('Balance:', self.__balance)
# a = BankAccount(101, 1000)
# a.deposit(500)
# a.withdraw(2000)
# a.show_balance()
# a.__balance = 5
# a.show_balance()

# 2
# class Student:
#     def __init__(self):
#         self.__marks = 0
#     def set_marks(self, m):
#         if m >= 0 and m <= 100:
#             self.__marks = m
#         else:
#             print('Marks must be 0 to 100')
#     def get_marks(self):
#         return self.__marks
# s = Student()
# s.set_marks(90)
# s.set_marks(150)
# s.marks = 150
# print(s.get_marks())

# 3
# class SecureFile:
#     def __init__(self, content, password):
#         self.__content = content
#         self.__password = password
#         self.__log = []
#     def read(self, password):
#         if password == self.__password:
#             return self.__content
#         self.__log.append('Unauthorized attempt')
#         return 'Wrong password'
# f = SecureFile('my secret', 'abc')
# print(f.read('xyz'))
# print(f.read('abc'))

# 4
# class Employee:
#     def __init__(self, salary):
#         self.__salary = salary
#         self.__log = []
#     def get_salary(self):
#         self.__log.append('salary viewed')
#         return self.__salary
#     def update_salary(self, new_salary):
#         if new_salary > self.__salary:
#             self.__salary = new_salary
#         else:
#             print('New salary must be higher')
# e = Employee(30000)
# e.update_salary(20000)
# e.update_salary(40000)
# print(e.get_salary())

# 5
# class Product:
#     def __init__(self, price, discount):
#         if price < 0:
#             price = 0
#         if discount > 70:
#             discount = 70
#         self.__price = price
#         self.__discount = discount
#     def get_final_price(self):
#         return self.__calculate()
#     def __calculate(self):
#         return self.__price - self.__price * self.__discount / 100
# p = Product(1000, 90)
# print(p.get_final_price())

# 6
# class Character:
#     def __init__(self):
#         self.__health = 100
#     def damage(self, points):
#         self.__health -= points
#         if self.__health < 0:
#             self.__health = 0
#     def heal(self, points):
#         self.__health += points
#         if self.__health > 100:
#             self.__health = 100
#     @property
#     def health(self):
#         return self.__health
# c = Character()
# c.damage(150)
# print(c.health)
# c.heal(500)
# print(c.health)

# 7
# class Engine:
#     def __init__(self):
#         self.__temperature = 50
#     def heat_up(self):
#         self.__temperature += 30
#     def cool_down(self):
#         self.__temperature -= 20
# class Car:
#     def __init__(self):
#         self.__engine = Engine()
#     def start_car(self):
#         self.__engine.heat_up()
#         print('Car started')
#     def cool_engine(self):
#         self.__engine.cool_down()
#         print('Engine cooled')
# car = Car()
# car.start_car()
# car.cool_engine()

# 8
# class ShoppingCart:
#     def __init__(self):
#         self.__items = []
#     def add(self, item):
#         self.__items.append(item)
#     def remove(self, item):
#         if item in self.__items:
#             self.__items.remove(item)
#     def get_items(self):
#         return self.__items.copy()
# cart = ShoppingCart()
# cart.add('pen')
# cart.add('book')
# items = cart.get_items()
# items.append('hack')
# print(cart.get_items())

# 9
# class BadAttendance:
#     def __init__(self):
#         self.attendance = []
# b = BadAttendance()
# b.attendance.append('anything')
# class Attendance:
#     def __init__(self):
#         self.__attendance = []
#     def mark(self, name):
#         self.__attendance.append(name)
#
#     def show(self):
#         print(self.__attendance.copy())
#
# g = Attendance()
# g.mark('Ravi')
# g.show()

# 10
# class Person:
#     def __init__(self, age):
#         self._age = age
#     @property
#     def age(self):
#         return self._age
#     @age.setter
#     def age(self, value):
#         if value > 0:
#             self._age = value
#         else:
#             print('Age must be positive')
# p = Person(20)
# p.age = 25
# print(p.age)
# p.age = -5
#
# class NoUnderscor e:
#     def __init__(self, age):
#         self.age = age
# n = NoUnderscore(20)
# n.age = -100
# print(n.age)
#
# class NoValidation:
#     def __init__(self, age):
#         self._age = age
#     @property
#     def age(self):
#         return self._age
#     @age.setter
#     def age(self, value):
#         self._age = value
# v = NoValidation(20)
# v.age = -100
# print(v.age)
