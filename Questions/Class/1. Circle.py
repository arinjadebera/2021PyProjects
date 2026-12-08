# Source: https://www.codesdope.com/practice/python-your-class/
"""Create a Cricle class and intialize it with radius. 
Make two methods getArea and getCircumference inside this class."""
class Cricle:
    def __init__(self, radius):
        self.radius = radius
    def getArea(self):
        return 22/7 * self.radius**2
    def getCircumference(self):
        return 2 * 22/7 * self.radius
