#SHREYASH DADGE 25ET014

# LENGTH OF STRING
str1 = input("enter the string:")
print("length of the string is :", len(str1))

# REVERSE OF STRING
print("reverse of the string is :", str1[::-1])

# EQUALITY CHECK OF TWO STRINGS
str2 = input("enter the string:")
if str1 == str2:
    print("the strings are equal")
else:
    print("strings are not equal")

# CHECK PALINDROME
if str1 == str1[::-1]:
    print("string is palindrome")
else:
    print("string is not palindrome")

# CHECK SUBSTRING
substr = input("enter a string:")
if substr in str1:
    print("yes substring is present")
else:
    print("no substring present")