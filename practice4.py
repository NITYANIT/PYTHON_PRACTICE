#1
for i in range(1,21):
  print(i)
#2
for i in range(1,11):
  print(57*i)
#3
for i in range(1,51):
  if(i==15):
    continue
  if(i%3==0):
    print(i)
#OR
for i in range(3,51,3):
  if(i==15):
    continue
  print(i)
#4
a=int(input("Enter the first num:"))
b=int(input("Ente the second num:"))
for i in range(1,1001):
  if ((i%a==0) && (i%b==0)):
    print(i)
    break
  

  
  
