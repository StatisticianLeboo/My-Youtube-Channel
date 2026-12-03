# check if mileage is greater or equal to 5k - service due else service not due
# user input mileage
current_mileage = int(input("Enter the mileage: "))
previous_mileage = int(input("Enter the previous mileage at last service: "))
mileage_driven = current_mileage - previous_mileage

#if mileage_driven >= 5000:
#    print("Service is due.")
#else:
#    print("Service is not due.")
    
    
## using elif to add more conditions - if mileage differnce is > 4000 and < 5000 almost due
if mileage_driven >= 4000 and mileage_driven < 5000:
    print("Service is almost due.")
elif mileage_driven >= 5000:
    print("Service is due.")
else:
    print("Service is not due.")
    
    
# using switch case - match case in python 3.10 and above   
# exam scores and grades
exam_score = int(input("Enter your exam score: "))

match exam_score:
    case x if x >= 80:
        print("Grade: A")
    case x if x >= 70:
        print("Grade: B")
    case x if x >= 60:
        print("Grade: C")
    case x if x >= 50:
        print("Grade: D")
    case _:
        print("Grade: F")