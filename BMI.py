while True: 
    weight = float(input("Enter weight in kg: "))
    height = float(input("Enter height in meter: "))
 
    print("The weight and height are:", weight, height)
 
    bmi = weight / (height * height)  
    if bmi < 18.5:
        print("Underweight")
    elif bmi >= 18.5 and bmi <= 24.9:
        print("Normal weight")
    elif bmi >= 25 and bmi <= 29.9:
        print("Overweight")
    elif bmi >= 30:
        print("Obese")
    
    status = input("If you want to continue press 1 else press 0 for exit: ")
    if status == "1":
        continue
    elif status == "0":
        break 
    else:
        print("Invalid number entered")
        
print("Program ends")