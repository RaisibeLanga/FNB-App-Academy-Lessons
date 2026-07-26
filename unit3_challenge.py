kilometers=int(input("How many kilometers do you want to drive? "))
price_per_litre=float(input("How much is your price per liter of petrol? "))

liters_needed=kilometers/10

total_cost=round (liters_needed * price_per_litre,2)


print(f"You will need {liters_needed} liters in total to travel for {kilometers} kilometers.")

print(f"Your total travel costs will be R{round(total_cost)}")