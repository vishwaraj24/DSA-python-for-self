#1
# for i in range (1,21):
#     if i%2==0:
#         print(i)

#2
# for i in range (1,11):
#     print(i*57)

#3
# for i in range (1,51):
#     if i%3==0:
#         print(i)

#4
a=int(input("Enter number"))
b=int(input("enter number"))

for i in range (1,1001):
    if i % a == 0 and i % b == 0:
        print(i)
        break