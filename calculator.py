num1=float(input("Enter the first number:"))
num2=float(input("Enter the second number:"))


user_results= f"first num: {num1} second num :{num2}" 
print(f"User inputs {user_results}")


if num2==0:
    print("You can not divide by zero!")

else:
    addition=round(num1+num2,2)
    subtraction=round(num1-num2,2)
    multiplication=round(num1*num2,2)
    division=round(num1/num2,2)
    floor_div=num1//num2
    modulus=num1%num2

print(f"{'Operation':<20}{'Results':>10}")
print("-" * 30)
print(f"{'Addition':<20}  {addition:>10}")
print(f"{'Subtraction':<20} {subtraction:>10}")
print(f"{'Multiplication':<20} {multiplication:>10}")
print(f"{'Division':<20} {division:>10}")
print(f"{'Floor Divison':<20} {floor_div:>10}")
print(f"{'Modulus':<20} {division:>10}")




