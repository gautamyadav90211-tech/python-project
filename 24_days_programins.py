# # list in python how to create
# L = []
# L
# L = [1.2,3,4,5]
# L2 = ["HELLO",456,True,5+6j] # all types of list
# #2d list
# L = [1,2,3,[4,5]]
# # 3d
# # L4 = [[[1,2],[[4,5]][[[8,8]]]


# # access list python
# fruits = ["apple", "banana", "mango", "orange"]

# print(fruits[0])  # apple
# print(fruits[1])  # banana
# print(fruits[2])  # mango
# print(fruits[3])  # orange

# numbers = [10, 20, 30, 40, 50]

# print(numbers[1:4])
# # [20, 30, 40]
#  # access list usint loops
#  fruits = ["apple", "banana", "mango"]

# for fruit in fruits:
#     print(fruit)

#     fruits = ["apple", "banana", "mango"]

# i = 0

# while i < len(fruits):
#     print(fruits[i])
#     i += 1


#     # access list in python replace the words

#     L = [1,2,3,4,5]
#     L[0]=100
#     L(-1)=200
#     # list in python is mutable you can change them

#     # add the list in python

# L = [100,200,300,400,500]
# L.append(1000)
# # append last me number ya string one ko add karta hai
# # exend me many string ya number ko add kar sakta hai
# L = [100,200,300,400,500]
# L.extend(1000, 2000, 3000)
# print(L)

# # insert bich me add karta hai
# L = [100,200,300,400,500]
# L.insert("1",2000)

# # delete list from
# L = [100, 200, 300, 400, 500]
# del L[0]

# print(L)
# # output [200, 300, 400, 500]
# # remove
# L = [100, 200, 300, 400, 500]

# L.remove(300)

# print(L)
# [100, 200, 400, 500]

# # pop
# L = [100, 200, 300, 400, 500]

# L.pop()

# print(L)
# [100, 200, 300, 400]

# # clear
# L = [100, 200, 300, 400, 500]

# L.clear()

# print(L)
# []

# # operation and function you have already learn in previous 
# L1 = [10, 20, 30]
# L2 = [40, 50, 60]

# print(L1 + L2)
# [10, 20, 30, 40, 50, 60]


# question 10 sa bada
number = int(input("enter a number: "))
if number >= 10:
  print("number is greater than 10")
else:
  print("number is smaller than 10")