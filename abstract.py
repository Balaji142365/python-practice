# 1
from abc import ABC, abstractmethod
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
#     @abstractmethod
#     def perimeter(self):
#         pass
# class Circle(Shape):
#     def __init__(self, r):
#         self.r = r
#     def area(self):
#         return 3.14 * self.r * self.r
#     def perimeter(self):
#         return 2 * 3.14 * self.r
# class Rectangle(Shape):
#     def __init__(self, l, b):
#         self.l = l
#         self.b = b
#     def area(self):
#         return self.l * self.b
#     def perimeter(self):
#         return 2 * (self.l + self.b)
# class Triangle(Shape):
#     def __init__(self, a, b, c, base, height):
#         self.a, self.b, self.c = a, b, c
#         self.base, self.height = base, height
#     def area(self):
#         return 0.5 * self.base * self.height
#     def perimeter(self):
#         return self.a + self.b + self.c
# for shape in [Circle(2), Rectangle(3, 4), Triangle(3, 4, 5, 4, 3)]:
#     print(shape.area(), shape.perimeter())
# class Square(Shape):
#     def area(self):
#         return 4
# Square()

# 2
# class PaymentGateway(ABC):
#     @abstractmethod
#     def authenticate(self):
#         pass
#     @abstractmethod
#     def pay(self, amount):
#         pass
#     @abstractmethod
#     def refund(self, amount):
#         pass
# class UPIPayment(PaymentGateway):
#     def authenticate(self):
#         print('UPI PIN checked')
#     def pay(self, amount):
#         print('Paid', amount, 'using UPI')
#     def refund(self, amount):
#         print('Refunded', amount, 'to UPI')
# class CardPayment(PaymentGateway):
#     def authenticate(self):
#         print('Card OTP checked')
#     def pay(self, amount):
#         print('Paid', amount, 'using Card')
#     def refund(self, amount):
#         print('Refunded', amount, 'to Card')
# class NetBankingPayment(PaymentGateway):
#     def authenticate(self):
#         print('Bank login checked')
#     def pay(self, amount):
#         print('Paid', amount, 'using NetBanking')
#     def refund(self, amount):
#         print('Refunded', amount, 'to Bank')
# for method in [UPIPayment(), CardPayment(), NetBankingPayment()]:
#     method.authenticate()  # main code does not care which type
#     method.pay(500)

# 3
# class VehicleControl(ABC):
#     @abstractmethod
#     def accelerate(self):
#         pass
#     @abstractmethod
#     def brake(self):
#         pass
#     @abstractmethod
#     def steer(self):
#         pass
# class CarControl(VehicleControl):
#     def accelerate(self):
#         print('Car speeds up')
#     def brake(self):
#         print('Car stops')
#     def steer(self):
#         print('Car turns')
# class BikeControl(VehicleControl):
#     def accelerate(self):
#         print('Bike speeds up')
#     def brake(self):
#         print('Bike stops')
#     def steer(self):
#         print('Bike turns')
# class TruckControl(VehicleControl):
#     def accelerate(self):
#         print('Truck speeds up slowly')
#     def brake(self):
#         print('Truck stops slowly')
#     def steer(self):
#         print('Truck turns slowly')
# for v in [CarControl(), BikeControl(), TruckControl()]:
#     v.accelerate()
#     v.brake()
#     v.steer()

# 4
# class DatabaseDriver(ABC):
#     @abstractmethod
#     def connect(self):
#         pass
#     @abstractmethod
#     def execute(self, query):
#         pass
#     @abstractmethod
#     def close(self):
#         pass
# class MySQLDriver(DatabaseDriver):
#     def connect(self):
#         print('MySQL connected')
#     def execute(self, query):
#         print('MySQL running:', query)
#     def close(self):
#         print('MySQL closed')
# class PostgresDriver(DatabaseDriver):
#     def connect(self):
#         print('Postgres connected')
#     def execute(self, query):
#         print('Postgres running:', query)
#     def close(self):
#         print('Postgres closed')
# class SQLiteDriver(DatabaseDriver):
#     def connect(self):
#         print('SQLite connected')
#     def execute(self, query):
#         print('SQLite running:', query)
#     def close(self):
#         print('SQLite closed')
# db = SQLiteDriver()
# db.connect()
# db.execute('SELECT * FROM students')
# db.close()

# 5
# class ReportGenerator(ABC):
#     @abstractmethod
#     def load_data(self):
#         pass
#     @abstractmethod
#     def process(self):
#         pass
#     @abstractmethod
#     def export(self):
#         pass
#     def run(self):
#         self.load_data()
#         self.process()
#         self.export()
# class PDFReport(ReportGenerator):
#     def load_data(self):
#         print('PDF: loading data')
#     def process(self):
#         print('PDF: processing data')
#     def export(self):
#         print('PDF: saved as PDF')
# class ExcelReport(ReportGenerator):
#     def load_data(self):
#         print('Excel: loading data')
#     def process(self):
#         print('Excel: processing data')
#     def export(self):
#         print('Excel: saved as Excel')
# PDFReport().run()
# ExcelReport().run()

# 6
# class RobotCommand(ABC):
#     @abstractmethod
#     def execute(self):
#         pass
#     @abstractmethod
#     def undo(self):
#         pass
# class PickCommand(RobotCommand):
#     def execute(self):
#         print('Robot picks object')
#     def undo(self):
#         print('Robot puts object back')
# class PlaceCommand(RobotCommand):
#     def execute(self):
#         print('Robot places object')
#     def undo(self):
#         print('Robot picks object again')
# class MoveCommand(RobotCommand):
#     def execute(self):
#         print('Robot moves forward')
#     def undo(self):
#         print('Robot moves back')
# for cmd in [PickCommand(), MoveCommand(), PlaceCommand()]:
#     cmd.execute()
#     cmd.undo()

# 7
# class MLModel(ABC):
#     @abstractmethod
#     def train(self, data):
#         pass
#     @abstractmethod
#     def predict(self, x):
#         pass
#     @abstractmethod
#     def evaluate(self, test_set):
#         pass
# class LinearRegressionModel(MLModel):
#     def train(self, data):
#         logic: y = m * x, so m = average of y/x
        # self.m = sum(y / x for x, y in data) / len(data)
    # def predict(self, x):
    #     return self.m * x
    # def evaluate(self, test_set):
    #     errors = [abs(self.predict(x) - y) for x, y in test_set]
    #     return sum(errors) / len(errors)
# class DecisionTreeModel(MLModel):
#     def train(self, data):
#         logic: split at the average x value
        # self.split = sum(x for x, y in data) / len(data)
        # self.low = min(y for x, y in data)
        # self.high = max(y for x, y in data)
    # def predict(self, x):
    #     if x < self.split:
    #         return self.low
    #     return self.high
    # def evaluate(self, test_set):
    #     errors = [abs(self.predict(x) - y) for x, y in test_set]
    #     return sum(errors) / len(errors)
# train_data = [(1, 2), (2, 4), (3, 6)]
# test_data = [(4, 8), (5, 10)]
# for model in [LinearRegressionModel(), DecisionTreeModel()]:
#     model.train(train_data)   # same loop for every model
#     print(type(model).__name__, 'error =', model.evaluate(test_data))

# 8
# def send_email(msg):
#     print('Email:', msg)
# def send_sms(msg):
#     print('SMS:', msg)
# def send_push(msg):
#     print('Push:', msg)
# kind = 'sms'
# if kind == 'email':
#     send_email('Hello')
# elif kind == 'sms':
#     send_sms('Hello')
# elif kind == 'push':
#     send_push('Hello')
# class Notifier(ABC):
#     @abstractmethod
#     def send(self, msg):
#         pass
# class EmailSender(Notifier):
#     def send(self, msg):
#         print('Email:', msg)
# class SMSSender(Notifier):
#     def send(self, msg):
#         print('SMS:', msg)
# class PushSender(Notifier):
#     def send(self, msg):
#         print('Push:', msg)
# for n in [EmailSender(), SMSSender(), PushSender()]:
#     n.send('Hello')

# 9
# class MediaPlayer(ABC):
#     @abstractmethod
#     def load(self):
#         pass
#     @abstractmethod
#     def play(self):
#         pass
#     @abstractmethod
#     def stop(self):
#         pass
# class MP3Player(MediaPlayer):
#     def load(self):
#         print('MP3 loaded')
#     def play(self):
#         print('MP3 playing')
#     def stop(self):
#         print('MP3 stopped')
# class WAVPlayer(MediaPlayer):
#     def load(self):
#         print('WAV loaded')
#     def play(self):
#         print('WAV playing')
#     def stop(self):
#         print('WAV stopped')
# class AACPlayer(MediaPlayer):
#     def load(self):
#         print('AAC loaded')
#     def play(self):
#         print('AAC playing')
#     def stop(self):
#         print('AAC stopped')
# for player in [MP3Player(), WAVPlayer(), AACPlayer()]:
#     player.load()
#     player.play()
#     player.stop()

# 10
class Sensor(ABC):
    def __init__(self, raw, factor):
        self._raw = raw          # hidden raw reading
        self._factor = factor    # hidden calibration factor
    @abstractmethod
    def read_value(self):
        pass
    @abstractmethod
    def calibrate(self):
        pass
    def get_reading(self):       # the only method users need
        return self.calibrate()
class TemperatureSensor(Sensor):
    def read_value(self):
        return self._raw
    def calibrate(self):
        return self.read_value() * self._factor
class PressureSensor(Sensor):
    def read_value(self):
        return self._raw
    def calibrate(self):
        return self.read_value() * self._factor
class HumiditySensor(Sensor):
    def read_value(self):
        return self._raw
    def calibrate(self):
        return self.read_value() * self._factor
for sensor in [TemperatureSensor(25, 1.1), PressureSensor(100, 0.9),
HumiditySensor(50, 1.2)]:
    print(type(sensor).__name__, sensor.get_reading())