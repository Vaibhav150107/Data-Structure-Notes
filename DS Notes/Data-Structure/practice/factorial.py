#factorial using recurssion
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
number= int(input( "Enter your number here:"))
print (f"The factorial of {number} is {factorial(number)}")

#fibonacci series
def fibonacci_recursive(n):
    if n<=0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive(n-1)+ fibonacci_recursive(n-2)
    #nth= ?= (n-2)th + (n-1)th
    # 5th = (5-2)+(5-1)
    #     = 7
    # here 7 is the plce not the value itself
    # 5th = 3rd + 4th
        # = (2nd + 1st)   &   (3rd + 2nd)
        # here is function is called .....so it is recurssion.....if recurssion is there, then there must be base case 
        # when we start from base condition nd form full series ...we use recurssion....have direct formula
for i in range(10):
    print (fibonacci_recursive(i), end ="")

#find sum of odd digits in a given number
user_num = int(input("Enter a number: "))

def sum_odd_recursive(n):
    if n == 0:
        return 0
    
    digit = n % 10
    
    if digit % 2 != 0:
        return digit + sum_odd_recursive(n // 10)
    else:
        return sum_odd_recursive(n // 10)

result = sum_odd_recursive(abs(user_num))
print(f"Sum of odd digits: {result}")




    