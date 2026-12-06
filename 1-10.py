# 1
# -------Bank Account Operations-------/
# class BankAccount:
#     def __init__(self, account_holder, balance):
#         self.account_holder = account_holder
#         self.balance = balance
#     def deposit(self, amount):
#         self.balance += amount
#     def withdraw(self, amount):
#         self.balance -= amount
#     def __str__(self):
#         return f"{self.account_holder}: {self.balance}"
#     def __add__(self, other):
#         return self.balance + other.balance
#     def __sub__(self, other):
#         return self.balance - other.balance
#     def __eq__(self, other):
#         return self.balance == other.balance
#     def __lt__(self, other):
#         return self.balance < other.balance
#     def __getattribute__(self, name):
#         print("Accessing:", name)
#         return object.__getattribute__(self, name)
#     def __setattr__(self, name, value):
#         if name == "balance" and value < 0:
#             raise ValueError("Balance cannot be negative")
#         object.__setattr__(self, name, value)
# a = BankAccount("Alice", 1000)
# b = BankAccount("Bob", 500)
# print(a)
# a.deposit(200)
# b.withdraw(100)
# print(a + b)
# print(a - b)
# print(a == b)
# print(a < b)
# try:
#     a.balance = -50
# except ValueError as e:
#     print("Error:", e)


# 2
# -------Shopping Cart-----/
# class CartItem:
#     def __init__(self, item_name, price, quantity):
#         self.item_name = item_name
#         self.price = price
#         self.quantity = quantity
#     def final_amount(self):
#         return self.price * self.quantity
#     def __str__(self):
#         return f"{self.item_name}: {self.price} x {self.quantity} = {self.final_amount()}"
#     def __add__(self, other):
#         return self.final_amount() + other.final_amount()
#     def __mod__(self, discount):
#         total = self.final_amount()
#         return total - (total * discount / 100)
#     def __lt__(self, other):
#         return self.final_amount() < other.final_amount()
#     def __ge__(self, other):
#         return self.quantity >= other.quantity
#     def __getattribute__(self, name):
#         print("Accessing:", name)
#         return object.__getattribute__(self, name)
#     def __setattr__(self, name, value):
#         if name == "quantity" and value < 1:
#             raise ValueError("Quantity cannot be less than 1")
#         object.__setattr__(self, name, value)
# a = CartItem("Laptop", 50000, 1)
# b = CartItem("Mouse", 500, 3)
# print(a)
# print(b)
# print(a + b)
# print(a % 10)
# print(a < b)
# print(a >= b)
# try:
#     b.quantity = 0
# except ValueError as e:
#     print("Error:", e)

# 3
# ---Product Price Comparison--
# class Product:
#     def __init__(self, name, price, quantity):
#         self.name, self.price, self.quantity = name, price, quantity
#     def total_price(self):
#         return self.price * self.quantity
#     def __str__(self):
#         return f"{self.name}: price={self.price}, qty={self.quantity}, total={self.total_price()}"
#     def __add__(self, other):
#         return self.total_price() + other.total_price()
#     def __mul__(self, n):
#         return Product(self.name, self.price * n, self.quantity)
#     def __gt__(self, other):
#         return self.total_price() > other.total_price()
#     def __eq__(self, other):
#         return self.price == other.price
#     def __getattr__(self, name):
#         return "Attribute not found"
#     def __setattr__(self, name, value):
#         if name == "price" and value < 0:
#             raise ValueError("Price cannot be less than 0")
#         super().__setattr__(name, value)
# p1, p2 = Product("Laptop", 50000, 2), Product("Phone", 20000, 3)
# print(p1, p2, sep="\n")
# print(p1 + p2, p1 * 2, p1 > p2, p1 == p2, p1.color, sep="\n")
# try:
#     p1.price = -10
# except ValueError as e:
#     print("Error:", e)

# 4
# ----Student Marks----
# class Student:
#     def __init__(self, name, marks):
#         self.name, self.marks = name, marks
#     def grade(self):
#         m = self.marks
#         return "A" if m >= 90 else "B" if m >= 75 else "C" if m >= 60 else "D" if m >= 40 else "F"
#     def __str__(self):
#         return f"{self.name}: marks={self.marks}, grade={self.grade()}"
#     def __add__(self, other):
#         return self.marks + other.marks
#     def __truediv__(self, n):
#         return Student(self.name, self.marks / n)
#     def __ge__(self, other):
#         return self.marks >= other.marks
#     def __lt__(self, other):
#         return self.marks < other.marks
#     def __getattribute__(self, name):
#         if not name.startswith("__"):
#             print(f"[access] {name}")
#         return super().__getattribute__(name)
#     def __setattr__(self, name, value):
#         if name == "marks" and not 0 <= value <= 100:
#             raise ValueError("Marks must be between 0 and 100")
#         super().__setattr__(name, value)
# s1, s2 = Student("Asha", 88), Student("Ravi", 72)
# print(s1)
# print("Sum:", s1 + s2)
# print("Half:", s1 / 2)
# print("s1 >= s2:", s1 >= s2)
# print("s1 < s2:", s1 < s2)
# try:
#     s1.marks = 150
# except ValueError as e:
#     print("Error:", e)

# 5
# -------Rectangle Area Comparison----
# class Rectangle:
#     def __init__(self, length, breadth):
#         self.length, self.breadth = length, breadth
#     def area(self):
#         return self.length * self.breadth
#     def __str__(self):
#         return f"Rectangle({self.length} x {self.breadth}), area={self.area()}"
#     def __add__(self, other):
#         return self.area() + other.area()
#     def __sub__(self, other):
#         return self.area() - other.area()
#     def __eq__(self, other):
#         return self.area() == other.area()
#     def __gt__(self, other):
#         return self.area() > other.area()
#     def __getattr__(self, name):
#         return "Attribute not found"
#     def __setattr__(self, name, value):
#         if name in ("length", "breadth") and value <= 0:
#             raise ValueError(f"{name} must be positive")
#         super().__setattr__(name, value)
# r1, r2 = Rectangle(5, 4), Rectangle(3, 6)
# print(r1, r2, sep="\n")
# print("Add:", r1 + r2)
# print("Sub:", r1 - r2)
# print("r1 == r2:", r1 == r2)
# print("r1 > r2:", r1 > r2)
# print("r1.color:", r1.color)
# try:
#     r1.length = -2
# except ValueError as e:
#     print("Error:", e)

# 6
# ------Employee Salary System----
# class Employee:
#     def __init__(self, name, salary):
#         self.name, self.salary = name, salary
#     def annual_salary(self):
#         return self.salary * 12
#     def __str__(self):
#         return f"{self.name}: salary={self.salary}, annual={self.annual_salary()}"
#     def __add__(self, other):
#         return self.salary + other.salary
#     def __mul__(self, months):
#         return self.salary * months
#     def __ne__(self, other):
#         return self.salary != other.salary
#     def __le__(self, other):
#         return self.salary <= other.salary
#     def __getattribute__(self, name):
#         if not name.startswith("__"):
#             print(f"[log] accessed: {name}")
#         return super().__getattribute__(name)
#     def __setattr__(self, name, value):
#         if name == "salary" and value < 10000:
#             raise ValueError("Salary cannot be below 10000")
#         super().__setattr__(name, value)
# e1, e2 = Employee("Asha", 40000), Employee("Ravi", 30000)
# print(e1)
# print("Add:", e1 + e2)
# print("Mul (6 months):", e1 * 6)
# print("e1 != e2:", e1 != e2)
# print("e1 <= e2:", e1 <= e2)
# try:
#     e1.salary = 5000
# except ValueError as e:
#     print("Error:", e)

# 7
# -------Book Object Comparison-----
# class Book:
#     def __init__(self, title, author, pages):
#         self.title, self.author, self.pages = title, author, pages
#     def reading_time(self):
#         return self.pages * 2  # minutes
#     def __str__(self):
#         return f"'{self.title}' by {self.author}, {self.pages} pages, reading time={self.reading_time()} min"
#     def __add__(self, other):
#         return self.pages + other.pages
#     def __floordiv__(self, days):
#         return self.pages // days
#     def __gt__(self, other):
#         return self.pages > other.pages
#     def __eq__(self, other):
#         return self.title == other.title
#     def __getattr__(self, name):
#         return f"Sorry, Book has no attribute '{name}'"
#     def __setattr__(self, name, value):
#         if name == "title" and not value.strip():
#             raise ValueError("Title cannot be empty")
#         if name == "pages" and value <= 0:
#             raise ValueError("Pages must be positive")
#         super().__setattr__(name, value)
# b1, b2 = Book("Python Basics", "Guido", 300), Book("Data Science", "Wes", 450)
# print(b1, b2, sep="\n")
# print("Add:", b1 + b2)
# print("Pages/day over 7 days:", b1 // 7)
# print("b1 > b2:", b1 > b2)
# print("b1 == b2:", b1 == b2)
# print("b1.publisher:", b1.publisher)
# for bad in (lambda: Book("", "X", 100), lambda: Book("Y", "X", -5)):
#     try:
#         bad()
#     except ValueError as e:
#         print("Error:", e)

# 8
# -------Time Duration-----
# class TimeDuration:
#     def __init__(self, hours, minutes):
#         self.hours, self.minutes = hours, minutes
#     def total_minutes(self):
#         return self.hours * 60 + self.minutes
#     def __str__(self):
#         return f"{self.hours}h {self.minutes}m"
#     def __add__(self, other):
#         return TimeDuration(*divmod(self.total_minutes() + other.total_minutes(), 60))
#     def __sub__(self, other):
#         diff = self.total_minutes() - other.total_minutes()
#         if diff < 0:
#             raise ValueError("Result cannot be negative")
#         return TimeDuration(*divmod(diff, 60))
#     def __eq__(self, other):
#         return self.total_minutes() == other.total_minutes()
#     def __gt__(self, other):
#         return self.total_minutes() > other.total_minutes()
#     def __getattr__(self, name):
#         return f"Invalid attribute '{name}'"
#     def __setattr__(self, name, value):
#         if name == "minutes" and not 0 <= value <= 59:
#             raise ValueError("Minutes must be between 0 and 59")
#         super().__setattr__(name, value)
# t1, t2 = TimeDuration(2, 45), TimeDuration(1, 30)
# print("t1:", t1, "| t2:", t2)
# print("Add:", t1 + t2)
# print("Sub:", t1 - t2)
# print("t1 == t2:", t1 == t2, "| 90 min == 1h 30m:", TimeDuration(1, 30) == TimeDuration(1, 30))
# print("t1 > t2:", t1 > t2)
# print("t1.seconds:", t1.seconds)
# for bad in (lambda: TimeDuration(1, 75), lambda: t2 - t1):
#     try:
#         bad()
#     except ValueError as e:
#         print("Error:", e)

# 9
# ------Laptop Specification------
# class Laptop:
#     def __init__(self, brand, ram, price):
#         self.brand, self.ram, self.price = brand, ram, price
#     def upgrade_ram(self, extra_ram):
#         self.ram += extra_ram
#     def __str__(self):
#         return f"{self.brand}: RAM={self.ram}GB, price={self.price}"
#     def __add__(self, other):
#         return self.price + other.price
#     def __mul__(self, qty):
#         return self.price * qty
#     def __lt__(self, other):
#         return self.price < other.price
#     def __eq__(self, other):
#         return self.ram == other.ram
#     def __getattribute__(self, name):
#         if not name.startswith("__"):
#             print(f"[access] {name}")
#         return super().__getattribute__(name)
#     def __setattr__(self, name, value):
#         if name in ("ram", "price") and value <= 0:
#             raise ValueError(f"{name} must be positive")
#         super().__setattr__(name, value)
# l1, l2 = Laptop("Dell", 8, 50000), Laptop("HP", 16, 65000)
# print(l1)
# print("Add:", l1 + l2)
# print("Bulk x10:", l1 * 10)
# print("l1 < l2:", l1 < l2)
# print("l1 == l2:", l1 == l2)
# l1.upgrade_ram(8)
# print("After upgrade:", l1)
# print("l1 == l2:", l1 == l2)
# try:
#     l1.price = -100
# except ValueError as e:
#     print("Error:", e)

# 10
# -------Game Player-----
# class Player:
#     def __init__(self, name, health, attack_power):
#         self.name, self.health, self.attack_power = name, health, attack_power
#     def attack(self, enemy):
#         enemy.health -= self.attack_power
#         print(f"{self.name} attacks {enemy.name} for {self.attack_power}! {enemy.name} health: {enemy.health}")
#     def __str__(self):
#         return f"{self.name}: health={self.health}, attack={self.attack_power}"
#     def __add__(self, other):
#         return self.attack_power + other.attack_power
#     def __sub__(self, other):
        # return max(0, self.health - other.attack_power)
    # def __gt__(self, other):
    #     return self.health > other.health
    # def __eq__(self, other):
    #     return self.attack_power == other.attack_power
    # def __getattr__(self, name):
    #     return f"Stat '{name}' is not available for this player"
    # def __setattr__(self, name, value):
    #     if name == "health":
    #         value = max(0, value)   # health never drops below 0
    #     super().__setattr__(name, value)
# p1, p2 = Player("Knight", 100, 30), Player("Orc", 80, 25)
# print(p1, p2, sep="\n")
# print("Combined attack:", p1 + p2)
# print("Knight health after Orc's attack:", p1 - p2)
# print("p1 > p2:", p1 > p2, "| p1 == p2:", p1 == p2)
# print("p1.mana:", p1.mana)
# p1.attack(p2)
# p1.attack(p2)
# p1.attack(p2)
# print(p2)