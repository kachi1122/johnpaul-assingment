#write a python program that
#take two numbers as input from the user
#converts both input into integers.
#calculate and display
#sum
#difference
#product
#quotient
num1=input("please enter your first number")
number1=int(num1)
num2=input("please enter your second number")
number2=int(num2)
sum=number1+number2
difference=number1-number2
product=number1*number2
if number2 != 0:
    quotient=number1/number2
    print("the sum is ",sum)
    print("the difference is ",difference)
    print("the product is ",product)
    print("the quotient is ",quotient)
else:
    print("the sum is ",sum)
    print("the difference is ",difference)
    print("the product is ",product)
    print("the quotient is undefined (division by zero)")
    