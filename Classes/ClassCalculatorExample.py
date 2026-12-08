import math
class calculator:
    def __init__(self, a,b):
        self.a = a
        self.b = b
    def Addition(self):
        addedValue = self.a + self.b
        print("{0} + {1} = {2}".format(self.a,self.b,addedValue))
    def Subtraction(self):
        subtractedValue = self.a - self.b
        print("{0} - {1} = {2}".format(self.a,self.b,subtractedValue))
    def Multiplication(self):
        multiplicatedValue = self.a * self.b
        print("{0} x {1} = {2}".format(self.a,self.b,multiplicatedValue))
    def Division(self):
        divisionValue = self.a / self.b
        remainderValue = self.a % self.b
        print("The quoient = {0} and the remainder = {1}".format(divisionValue,remainderValue))

class advCalculator(calculator):
    def floorDivision(self):
        floorDividedValue = self.a // self.b
        print("The nearest rounded of to the value of {0} and {1} = {2}".format(self.a,self.b,floorDividedValue))
    def Exponent(self):
        exponentValue = self.a ** self.b
        print("{0} to the power of {1} = {2}".format(self.a,self.b,exponentValue))
    def squareRoot(self):
        import math
        squareRootOf1Value = math.sqrt(self.a)
        squareRootOf2Value = math.sqrt(self.b)
        print("The square root of {0}={1} and {2}={3}".format(self.a,squareRootOf1Value, self.b, squareRootOf2Value))    

class trigCalculator(calculator):
    def Sin(self):
        sinValue1 = math.sin(a)
        sinValue2 = math.sin(b)
        print("The sin{0}={1} and sin{2}={3}".format(a,sinValue1(a),b,sinValue2(b)))
    def Cos(self):
        cosValue1 = math.cos(a)
        cosValue2 = math.cos(b)
        print("The cos{0}={1} and cos{2}={3}".format(self.a,cosValue1(a),self.b,cosValue2(b)))    

print ("This is an online calculator \n A) Addition \n B) Subtraction \n C) Multiplication \n D) Division \n E) Divide and round of to the nearest value \n F) Exponent \n G) Square Root \n H) Sin \n I) Cos")

while (True):
    Option=str.capitalize(input("Select an Arithmetic Operation (A,B,C,D,E,F,G,H,I): "))
    if Option in ("A","B","C","D","E","F","G","H","I"):
        a=int(input("Enter First Number: "))
        b=int(input("Enter Second Number: "))
        Values = calculator(a,b) and advCalculator(a,b) #and trigCalculator(a,b)
        if Option == "A":
            Values.Addition()
        elif Option == "B":
            Values.Subtraction()
        elif Option == "C":
            Values.Multiplication()
        elif Option == "D":
            Values.Division()
        elif Option == "E":
            Values.floorDivision()
        elif Option == "F":
            Values.Exponent()
        elif Option == "G":
            Values.squareRoot()
        elif Option == "H":
            Values.Sin()
        elif Option == "I":
            Values.Cos()
        else:
            print ("Invaild Input")
    ContinueFurther=str.capitalize(input("Enter whether do you want to continue (Yes/No):"))
    if ContinueFurther in ("Yes","No"):
        if ContinueFurther == "Yes":
            continue 
        elif ContinueFurther == "No":
            break