#assignment
class Vehicles:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model= model
        self.price= price
    def car_brand(self):
        print(f"Your car brand is {self.brand}")
    def car_model(self):
        print(f"Your car model is {self.model}")
    def car_price(self):
        print(f"Your car price is {self.price}")
class CarDealers(Vehicles):
    def __init__(self, brand, model, price, country):
        super().__init__(brand, model, price)
        self.country = country
    def your_country(self):
        print(f"All car models are available in {self.country}.")
car1 = Vehicles("Toyota", "Fielder", 1800000)
country1 = CarDealers("Mercedes", "GLE", 11000000, "Kenya")

car1.car_brand()
country1.your_country()

#polymorphism challege
class Animal:
    def move(self):
        pass
class Cow(Animal):
    def move(self):
        print("Cow moves by walking")
class Snake(Animal):
    def move(self):
        print("Snake move by gliding")
class Hen(Animal):
    def move(self):
        print("Hen moves by flying")
cow = Cow()
snake = Snake()
hen = Hen()
animal = [cow, snake, hen]
for animals in animal:
    animals.move()