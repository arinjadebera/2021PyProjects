"""Create a Student class and initialize it with name and roll number. Make methods to :
1. Display - It should display all informations of the student.
2. setAge - It should assign age to student
3. setMarks - It should assign marks to the student."""
class student:
    def __init__(self, name, rollNumber):
        self.name = name
        self.rollNumber = rollNumber
    def display(self):
        print (self.name, self.rollNumber)
    def setAge(self, age):
        self.age = age
    def setMarks(self, marks):
        self.marks = marks
    
student("Kamalsri", 9)

