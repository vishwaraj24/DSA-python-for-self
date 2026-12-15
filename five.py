#1
# roll_n0=(101,105,102,101,108,105,110)
# print(set(roll_n0))


#2
employee =[(101,"Alice",50000),
           (102,"Bob",65000),
           (103,"charlie",45000)]
id=int(input("enter employ id"))

for emp in employee:
    if id==emp[0]:
        print (emp)
    if id==102:
        print(emp)    
    if id==103:
        print(emp)    
else:
     print("not found")    