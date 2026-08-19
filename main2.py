class Veicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def display_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
    def start(self):
        print("The vehicle is starting")
class Car(Veicle):
    def __init__(self,brand,model, fuel_type):
        super().__init__(brand,model)
        self.fuel_type = fuel_type
    def start(self):
        print("The car is starting with a push-button")
    def display_car_info(self):
        self.display_info
        print("Fuel Type:", self.fuel_type)
car1 = Car("Toyata", "Camry", "Peterol")
car1.display_car_info()
car1.start()
print ("Is Car a subclass of a Vehicle?", issubclass(Car, Veicle))

