# simple statement(Easy)

age = 20
if age >= 18:
    print("you are adulte")

# check whether a number is positive

number = 20
if number > 0:
    print("positive Number:")

# check whether a number is greater than 100
 
number = 150
if number >= 100:
    print("Number is greater than 100:")

#check whether a student passed 

marks = 75
if marks >= 45:
    print("student passed:")

#=============================
# PART2:IF-ELSE STATEMENT
#=============================
# Even and odd 

number = 7
if number %2 == 0:
    print("even number:")
else:
    print("odd number:")

# positive and not positive

number =-5
if number > 0:
    print("positive")
else:
    print("not positive")

# pass or fail

marks = 78
if marks >= 45:
    print("pass")
else:
    print("fail")

# find the greater two numbers

a = 25
b = 18
if a > b:
    print("A is greater")
else:
    print("B is greater")

# check voting-age condition (practice example:)

age = 17
if age >= 18:
    print("Age condition is met")
else:
    print("Age condition is not met")


# =============================================
# IF-ELIF-ELSE STATEMENT
#=======================
#=============================================

# positive and negative,zero

number = 0
if number > 0:
    print("positive")
elif number < 0:
    print("negative")
else:
    print("zero")

# Greade calculator

marks = 95
if marks >= 100:
    print("Greade A")
elif marks >= 85:
    print("Greade B")
elif marks >= 70:
    print("Greade C")
elif marks >= 60:
    print("Greade D")
else:
    print("Faill")

# Day number

day = 3
if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Suturday")
elif day == 7:
    print("Sunday")
else:
    print("Invalid day number")

# find the largest three numbers
a = 20
b = 50
c = 40
if a >= b and a >= c:
    print("a is largeast ")
elif b >= a and b >= c:
    print("b is largeast")
else:
    print("c is largeast ")

#Simple calculator using if-elif-else
a = 20
b = 5
operator = "*"

if operator == "+":
    print(a+b)
elif operator == "-":
    print(a-b)
elif operator == "*":
    print(a*b)
elif operator == "/":
    if b != 0:
        print(a/b)
    else:
        print("can not divide by zero")
else:
    print("Invalid operator")

# ============================
# NASTED IF STATEMENTS
#=============================



