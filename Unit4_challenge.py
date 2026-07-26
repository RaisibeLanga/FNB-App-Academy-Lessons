 #The smart ATM Withdrawal Simulator

Balance= 1000.00

withdrawal=float(input("How much would you like to withdraw? "))



if withdrawal<=0 :
    print("Invalid amout")

elif withdrawal >Balance:
    print("Invalid amount")


else:
   Balance-=withdrawal
   print(f'Withdrawal successful your new balance is R{Balance}')



