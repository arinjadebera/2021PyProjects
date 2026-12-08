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
   # Printing the Details of the students
    def studentList(*students):
        for x in range(len(students)):
           for y in studentDetails:
               print("NAME: {0}\nGRADE: {1}\nSUBJECT: {2}\nMARKS: {3}".format(y[0],y[1],y[2],y[3]))    
   # Printing the percentage of the student's marks
    def percentage(self):
       percent=self.marks/self.totalMarks*100
       print("PERCENTAGE:",percent,"%")
   # Printing the default remarks of the students
    def remarks(self):
        if self.marks <=25:
            print("REMARKS: FAIL. Better luck next time.")
        elif self.marks <= 50:
            print("REMARKS: FAIL. Did your best!")
        elif self.marks >=50 and self.marks <75:
            print("REMARKS: PASS. Well Done!")
        elif self.marks >=75 and self.marks <=100 :
            print("REMARKS: PASS. Excellent!")
        else:
            print("""Invaid Input
            Your marks are higher than 100""")

student1=student("kamalisri",8,"computer programming",99,100)
student1.studentList()
student1.percentage()
student1.remarks()


        