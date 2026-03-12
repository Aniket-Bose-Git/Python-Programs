num_1=int(input("Enter 1st Number:"))
num_2=int(input("Enter 2nd Number:"))
Operation=int(input("Choose your Operation: 1.Addition 2.Subtraction 3.Multiplication 4.Division:"))
Addition=num_1+num_2
Subtraction=num_1-num_2
Multiplication=num_1*num_2
Division=num_1/num_2
if Operation==1:
  print("Addition of your given numbers is:",Addition)
elif Operation==2:
  print("Substraction of your given numbers is:",Subtraction)
elif Operation==3:
  print("Multiplication of your given numbers is:",Multiplication)
elif Operation==4:
  print("Division of your given numbers is:",Division)
else:
  print("Invalid operation")