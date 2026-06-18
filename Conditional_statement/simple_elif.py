"""a=int(input("Enter the number"))
if a>0:
    print("The number is positive")
elif a<0:
    print("The number is negative")
else:
    print("The number is zero")"""




print("*******************************************************************************************")


# number=int(input("Enter the number"))
# if number>0 and number%2==0:
#     print("The number is positive and even")
# elif number<0 and number%2!=0:
#     print("The number is negative and odd")
# elif number>0 and number%2!=0:
#     print("The number is positive and odd")
# elif number<0 and number%2==0:
#     print("The number is negative and even")
# else:
#     print("The number is zero")


print("*******************************************************************************************")

"""percent=int(input("Enter the percentage"))
hindi=int(input("Enter the marks of hindi"))
english=int(input("Enter the marks of english"))
math=int(input("Enter the marks of math"))
science=int(input("Enter the marks of science"))
sst=int(input("Enter the marks of sst"))
total=hindi+english+math+science+sst
percent=total/5
if(percent>=75):
    print("Honours")
elif(percent>=60 and percent<75):
    print("First Division")
elif(percent>=45 and percent<60):
    print("Second Division")
elif(percent>=33 and percent<45):
    print("Third Division")
else:
    print("Fail")


print("*******************************************************************************************")

age=int(input("Enter the age"))
salary=int(input("Enter the salary"))
if age>=18:
    print("You are 18 years old eligible(agewise)")
    if salary>=30000:
        print("You are eligible salarywise")
        print("completely eligible for loan")
    else:
        print("You are not eligible salarywise")
else:
    print("You are not eligible agewise")

print("*******************************************************************************************")

a=int(input("Enter the first number"))
b=int(input("Enter the second number"))
c=int(input("Enter the third number"))
print("A=",a)
print("B=",b)
print("C=",c)
if a>b and a>c:
    print("A is greater than B")
elif a<b and a<c:
    print("A is less than B")

else:
    print("A is equal to B")"""

print("*******************************************************************************************")

"""print("login portal")
n=input("Enter the name")
if n=="anshu":
    print("The name is correct")
    p=int(input("Enter the password"))
    if p==1234:
        print("Password is correct")
        print("Welcome to the page")
    else:
        print("Password is incorrect")

elif n=="star":
    print("UserName is correct")
    pin=int(input("Enter the pin"))
    if pin==4321:
        print("Pin is correct")
        print("Welcome to the page")
    else:
        print("Pin is incorrect")
else:
    print("Name is incorrect")


print("*******************************************************************************************")


print("*******************************************************************************************")

att=int(input("Enter the attendence percentage"))
if att>=100:
    print("Eligible for the exam")
elif att>=80:
    print("meet the class teacher")
elif att>=60:
    print("meet the hod")
elif att>=45:
    print("meet the principle")"""


print("*******************************************************************************************")

"""month=int(input("Enter the number of the month"))
match month:
    case 1:
        print("january")
        a=int(input("Enter the first number"))
        match a:
            case 1:
                print("monday")
    case 2:
        print("February")
    case 3:
        print("march")
    case 4:
        print("april")
    case 5:
        print("may")
    case 6:
        print("june")
    case 7:
        print("july")
    case 8:
        print("august")
    case 9:
        print("september")
    case 10:
        print("october")
    case 11:
        print("november")
    case 12:
        print("december")
    case _:
        print("Invalid input")"""


print("*******************************************************************************************")

"""a=int(input("Enter the first number"))
b=int(input("Enter the second number"))
o=int(input("Enter the number , 1 for add ,2 for subtract , 3 for multiplication , 4 for division"))
match o:
    case 1:
        print(a+b)
    case 2:
        print(a-b)
    case 3:
        print(a*b)
    case 4:
        print(a/b)
    case _:
        print("Invalid input")"""

print("*******************************************************************************************")

print("Days Check")
a=int(input("Enter the day"))
match a:
    case 1|2|3|4|5:
        print("Weekdays")
    case 6|7:
        print("Weekends")
    case _:
        print("Invalid input")

print("*******************************************************************************************")

print("Check the Vowels")
v=input("Enter the vowel")
match v:
    case "a"|"e"|"i"|"o"|"u":
        print("vowels")
    case _:
        print("Invalid input")













