carDetails = []
class car:
    def __init__(self, brand, model, color, price):
        self.brand = brand
        self.model = model
        self.color = color
        self.price = price 
        toList =  brand, model, color, price
        carDetails.append(toList)
   # Printing the Details of the cars
    def carList(*cars):
        for x in range(len(cars)):
           for y in carDetails:
               print("BRAND: {0}\nMODEL: {1}\nCOLOR: {2}\nPRICE: {3}".format(y[0],y[1],y[2],y[3]))  
car1=car('kia','sonet','metallic',2000000)

car.carList()
