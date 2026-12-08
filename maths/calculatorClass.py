class calculator:
    def __init__(self, firstNumber,secondNumber):
        self.firstNumber = firstNumber
        self.secondNumber = secondNumber
    def Addition(self):
        addedValue = self.firstNumber + self.secondNumber
        print("{0} + {1} = {2}".format(self.firstNumber,self.secondNumber,addedValue))
    def Subtraction(self):
        subtractedValue = self.firstNumber - self.secondNumber
        print("{0} - {1} = {2}".format(self.firstNumber,self.secondNumber,subtractedValue))
    def Multiplication(self):
        multiplicatedValue = self.firstNumber * self.secondNumber
        print("{0} x {1} = {2}".format(self.firstNumber,self.secondNumber,multiplicatedValue))
    def Division(self):
        divisionValue = self.firstNumber / self.secondNumber
        remainderValue = self.firstNumber % self.secondNumber
        print("The quoient = {0} and the remainder = {1}".format(divisionValue,remainderValue))
    def floorDivision(self):
        floorDividedValue = self.firstNumber // self.secondNumber
        print("The nearest rounded of to the value of {0} and {1} = {2}".format(self.firstNumber,self.secondNumber,floorDividedValue))
    def Exponent(self):
        exponentValue = self.firstNumber ** self.secondNumber
        print("{0} to the power of {1} = {2}".format(self.firstNumber,self.secondNumber,exponentValue))
    def squareRoot(self):
        import math
        squareRootOf1Value = math.sqrt(self.firstNumber)
        squareRootOf2Value = math.sqrt(self.secondNumber)
        print("The square root of {0} is {1} and {2} is {3}".format(self.firstNumber,squareRootOf1Value, self.secondNumber, squareRootOf2Value))


print ("This is an online calculator \n A) Addition \n B) Subtraction \n C) Multiplication \n D) Division \n E) Divide and round of to the nearest value \n F) Exponent \n G) Square Root")

while (True):
    Option=str.capitalize(input("Select an Arithmetic Operation (A,B,C,D,E,F,G): "))
    if Option in ("A","B","C","D","E","F","G"):
        a=float(input("Enter First Number: "))
        b=float(input("Enter Second Number: "))
        calculatingValues = calculator(a,b)
        if Option == "A":
            calculatingValues.Addition()
        elif Option == "B":
            calculatingValues.Subtraction()
        elif Option == "C":
            calculatingValues.Multiplication()
        elif Option == "D":
            calculatingValues.Division()
        elif Option == "E":
            calculatingValues.floorDivision()
        elif Option == "F":
            calculatingValues.Exponent()
        elif Option == "G":
            calculatingValues.squareRoot()
        else:
            print ("Invaild Input")
    ContinueFurther=str.capitalize(input("Enter whether do you want to continue (Yes/No):"))
    if ContinueFurther in ("Yes","No"):
        if ContinueFurther == "Yes":
            continue 
        elif ContinueFurther == "No":
            break