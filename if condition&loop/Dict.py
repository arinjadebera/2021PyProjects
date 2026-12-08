studentList=[]
while (True):
    a=str(input("Enter Name: "))
    b=str(input("Enter Grade: "))
    c=str(input("Enter Subject: "))
    d=int(input("Enter Marks: "))
    e=str(input("Enter Remarks: "))
    studentInfo={
        "Name":a,
        "Grade":b,
        "Subject":c,
        "Marks":d,
        "Remarks":e
    }
    studentList.append(studentInfo)
    continueFuther=input("Do you want to continue with next student: ")
    if continueFuther.capitalize=="No":
        break
    
highest=0
topStudent=None
for s in studentList:
   marks=float(s["Marks"])
   if(marks>highest):
       highest=marks
       topStudent=s
 
print("Topper in class is {0} with of marks{1}".format(topStudent["Name"],topStudent["Marks"]))