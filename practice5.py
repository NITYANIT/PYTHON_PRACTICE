#1
seti={101,105,102,101,108,105,110}
for i in seti:
  print(i)
#2
empid=int(input("Enter the input employee id:"))
example=((101,"Alice",50000),(102,"Bob",65000),(103,"Charlie",45000))
found=false
for emp in example:
  if(empid==emp[0]):
       found=true
       break
if(found==False): 
  print("Employee not found")
  
