#ADVANCED CALCULATOR BY MAITE
#IF/ELIF/ESSE+INT()

print("WELCOME TO MY ADVANCED CALCULATOR")
a=int(input(""enter the first number : "))
b=int(input(""enter the second number : "))
choice=input ("which operation do you want to peform ?  + or - or / or * :  ")

if choice == "+":
print("Answer is :,a+b )
elif choice == "-" :
print("Answer is :,a-b )
elif choice == "*" :
print("Answer is :, a*b )
elif choice == "/" :
print("Answer is :,a/b )
else:
print("error occured due to an unknown operation,kindly try + or - or / or * :")
