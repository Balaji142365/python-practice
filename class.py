# class Employ:
#     total=0
#     def __init__(self,x,y):
#         self.x=x
#         self.y=y
#         self.total+=1
# v1=Employ(7,3)
# v2=Employ(5,8)
# print(v1.x+v1.y)
# print(v2.x-v2.y)
# print(v1.x*v1.y)
# print(v1.x*v2.x)
# print(Employ.total)

# class Swiggy:
#     offer = 0.3
#     def __init__(self, un, orders=None, one=False):
#         self.username = un
#         self.orders = orders if orders is not None else []
#         self.one = one
#     def display(self):
#         print(f"username: {self.username}")
#         print(f"orders: {self.orders}")
#         print(f"swiggy one: {self.one}")
#     @classmethod
#     def menu_display(cls):
#         print("chicken biryani: 230")
#         print("mutton biryani: 300")
#         print("prawns biryani: 450")
#         print("mushroom 65: 350")
#     @classmethod
#     def new_offer(cls, new):
#         cls.offer = new
#     def order(self, item_name):
#         self.orders.append(item_name)
#     def order_history(self):
#         print(self.orders)
#
# s1 = Swiggy("balaji", ["mutton biryani family pack"], True)
# s1.order_history()
# s1.order("Cheese pasta")
# s1.order_history()
# s1.display()

# class Bank:
#     bank_name="SBI"
#     def __init__(self,name,accno,balance=0):
#         self.name=name
#         self.accno=accno
#         self.balance=0
#     def display(self):
#         print(f"name: {self.name}")
#         print(f"accno: {self.accno}")
#         print(f"balance: {self.balance}")
#     def deposite(self,amount):
#         self.balance+=amount
#     def withdraw(self,amount):
#         self.balance-=amount
# b1=Bank("Balaji",10234)
# b1.display()
# b1.deposite(2500)
# b1.withdraw(2000)
# b1.display()

# class Bank:
#     bank_name = "SBI"
#     def __init__(self, name, accno, pin, balance=0):
#         self.name = name
#         self.accno = accno
#         self.balance = balance
#         self.pin = pin
#     def display(self):
#         print(f"name: {self.name}")
#         print(f"accno: {self.accno}")
#         print(f"balance: {self.balance}")
#     def deposite(self, amount):
#         self.balance += amount
#         print(f"Deposited: {amount}")
#     def withdraw(self, amount):
#         entered_pin = int(input("Enter your pin: "))
#         if entered_pin != self.pin:
#             print("Wrong pin")
#             return
#         if amount > self.balance:
#             print("Insufficient balance")
#             return
#         self.balance -= amount
#         print(f"Withdraw: {amount}, New balance: {self.balance}")
# b1 = Bank("Balaji", 10234, 1234)
# b1.display()
# b1.deposite(3000)
# b1.withdraw(2000)
# b1.display()