"""Create a Temprature class. Make two methods :
1. convertFahrenheit - It will take celsius and will print it into Fahrenheit.
2. convertCelsius - It will take Fahrenheit and will convert it into Celsius."""
class Temprature:
    def convertCelsius(self, Fahrenheit):
        return ( Fahrenheit - 32 ) * 5/9
    def convertFahrenheit(self, Celsius):
        return ( Celsius * (9/5) ) + 32

