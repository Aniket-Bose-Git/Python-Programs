A = int(input("Enter any number:"))
count = 0
for i in range(1,A+1):
  if A%i==0:
    count=count+1
if count==2:
  print("It's a Prime Number")
else:
  print("It's not a prime number") 