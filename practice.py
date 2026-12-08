import matplotlib.pyplot as plt 
data = [23,45,31,40,35]
plt.bar(['a1','a2','a3','a4','a5', data])
plt.title('Bar Title')
plt.xlabel('Area covered')
plt.ylabel('No of people')
plt.show()


Car = []
class carDetails:
    def __init__(self, brand, model, yearm, color, price):
        self.brand = brand
        self.model = model
        self.yearm = yearm
        self.color = color 
        self.price = price
        toList= brand.capitalize(), model.capitalize(), yearm, color.capitalize(), price
        Car.append(toList)

   


kia=carDetails(input('Enter name: '), input('Enter grade: '), input('Enter subject: '), input('Enter marks: '), input('Enter total marks: '))
print(kia.__dict__)






import math
class calculator:
    def add(self,a, b):
        return a+b
class scientificCalculator(calculator):
    def __init__(self,a,b):
        sum = add(a,b)
        total = math.sin(sum)
        print(total)
    
  
calc = scientificCalculator()
calc.add(30,60)







studentDetails = []
class student:
    def __init__(self, name, grade, subject, marks,totalMarks):
        self.name = name
        self.grade = grade
        self.subject = subject
        self.marks = marks 
        self.totalMarks = totalMarks
        toList= name.capitalize(), grade, subject.capitalize(), marks, totalMarks
        studentDetails.append(toList)

   


student1=student(input('Enter name: '), input('Enter grade: '), input('Enter subject: '), input('Enter marks: '), input('Enter total marks: '))
print(student1.__dict__)