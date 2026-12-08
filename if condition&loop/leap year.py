#Year to check if it is a leap year or not 
year=int(input("Enter the Year to check if it is a leap year : "))

if year%4==0:
    print ("It is a leap year.")
elif year%4!=0:
    print ("{0} is a not a leap year.".format(year))
    
    
print ("Hear is the calender of the {0}".format (year))


import calendar 
yy=year
mm=2
print (calendar.month(yy,mm))

