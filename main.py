class Transport:
    def __init__(self, name, speed):
     self.name = name
     self.speed = speed

    def info(self):
       print(f"{self.name}, скорость: {self.speed} км/ч")

    def move(self):
       print(f"{self.name} движется")

    def __str__(self):
       return f"{self.__class__.__name__}: {self.name}, {self.speed} км/ч"

class Car(Transport):
    def move(self):
       print(f"{self.name} едет по дороге")

class bycicle(Transport):
   def move(self):
      print(f"{self.name} катится по велодорожке")

class plane(Transport):
   def __init__(self, name, speed, battery):
      super().__init__(name, speed)
      self.battery = battery

   def move(self):
      super().move()
      print(f"Остаток заряда: {self.battery}%")

   def __str__(self):
      return super().__init__() + f", заряд{self.battery}%"

transport = [
   
   Car("Toyota", 120)
   Bicycle("Giant", 25)
   Plane("Boeing", 900, 10000)
   ElectricCar("Tesla", 150, 80)
]


for t in Transport:
   t.info()
   t.move()
   print(t)
   print("-" * 30)
   