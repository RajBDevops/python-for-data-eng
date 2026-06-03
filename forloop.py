# a = int(input("please enter the desire value"))
# for i in range(1,a+1,2):
#     print(" " * ((a - i)//2), end="")
#     print("* " *i)
# for i in range(a - 2, 0, -2):
#     print(" " * ((a - i)//2), end="")
#     print("* " * i)

# a = int(input ("please eneter the desire no.of stars lines "))

# for i in range (1, a+1):
#     for j in range (1, i+1):
#         print('*', end=' ')
#     print()
# # a = int(input ("please eneter the desire no.of stars lines in square "))
# for i in range (1, a+1):
#     for j in range (1, a+1):
#         print('*', end=' ')
#     print()

# a = int(input ("please eneter the desire no.of stars lines in rectangle "))
# for i in range (1, a-1):
#     for j in range (1, a+1):
#         print('*', end=' ')
#     print()

# a= input("please enther the string ")
# count = 0
# for i in a:
#     if i in 'aeiouAEIOU':
#         count += 1
# print ("no.of vowels", count)

#Write a program to print numbers from 1 to 10 using loop.
# a=int(input("please enter the number "))
# for i in range (1, a+1):
#     print (i)

#Take a number from user and check whether it is even or odd.
# a=int(input("please enter the number "))

# if a%2==0:
#     print(a,"its is even number")
# else:
#     print(a,"its is odd number")

#Find sum of numbers from 1 to 100.
# import math
# a=int(input("please enter the number "))
# count = 0
# for i in range (1, a+1):
#     count= count+i
#     print(i)
# print("total count", count)

#Print multiplication table for a given number.
# a=int(input("please enter the number "))
# for i in range (1, 11):
#     print(a,"x",i,"=" ,i*a)

#Find factorial of a number.
# a=int(input("please enter the factorial number "))
# mul=1
# for i in range (1, a+1):
#     mul= i*mul
# print(mul)

#Reverse a Number
# a = input("Please enter the value: ")

# rev = ""

# for i in a:
#     rev = i + rev

# print("Reverse number is:", rev)
## OR###
# num = input("Please enter the value: ")
# reverse= num[::-1]
# print("your reverse number is", reverse)

#Check whether a number is palindrome or not.
# num = input("Please enter the value: ")
# reverse= num[::-1]
# if num == reverse:
#     print("this number is palindrome")
# else:
#    print("this number is not palindrome")

#Count number of digits in a number.

# num = int(input("Please enter the value: "))
# count =0
# for i in str(num):
#     count= count+1
# print("it is a", count, "digits number")

#Count spaces in a string
# name=input("please enter the sting with spaces ")
# count = 0
# for i in str(name):
#     if i== " ":
#         count = count+1
# print ("number of spaces", count)
# Count uppercase and lowercase letters in a string.
# name=input("please enter the sting with upper and lower cases ")
# upper_case = 0
# lower_case =0

# for i in str(name):
#     if i.isupper():
#         upper_case= upper_case+1

#     elif  i.islower():
#             lower_case= lower_case+1
#     else:
#         print("please check your name")
# print("upper case letter count ", upper_case)
# print("lower case letter count ", lower_case)
# print("no.of letter in a string is",upper_case+lower_case )
#Remove duplicates from a list.
# a = input("please enter the list values separated by space: ").split()

# new_list = []

# for i in a:
#        if i not in new_list:
#         new_list.append(i)
# print(new_list)
#Find largest number in a list.
# a = input("please enter the list values: ").split()
# numbers = []
# for i in a:
#     numbers.append(int(i))

# print("Largest number is:", max(numbers))

#Find second largest number in a list.

# a = input("please enter the list values: ").split()
# numbers = []
# for i in a:
#   numbers.append(int(i))
#   numbers.sort()
# print("Second Largest number is:", numbers[-2], )
# enter the sutdents marks and subject, total and avarage
# a=input("enter the no.of subjects ")
# b=["telugu", "English"]
# total =0
# avg= 0
# for sub in b:
#   marks=int(input("please enter the marks in "+sub+":" ))
#   total= total + marks
#   avg= total/len(b)
# print("total marks", total)
# print("average of marks", avg)
#Merge two lists.
# a=[12, 36,37]
# b=[1, 2 , 4]
# c= a+b
# print(c)
# today our task is write a program, to find out the special charater in a string, and eliminate 
# that and print only string
# a=input("please enter the string ")
# result=""
# for i in a:
#     if i.isalpha() or i ==" ":
#         result+=i
# print("correct name", result)    
    # else:
    #     print("nothing")
#Find common elements between two lists.

# a=[12, 36,37,1,2]
# b=[1, 2 , 4]
# c=[]
# for i in  a:
#     for j in  b:
#         if i==j:
#             c.append(i)
# print(c)
#write a python program to check if two strings are anagrams
a = input("Enter first string: ")
b = input("Enter second string: ")

if sorted(a) == sorted(b):
    print("Strings are anagrams")
else:
    print("Strings are not anagrams")