first_name=input("Enter your first name: ")
surname=input("Enter your surname: ")
age=int (input("Enter your age: "))
favourite_number=float(input("Enter your favourite number: "))

full_name= f"{first_name} {surname}"
age_in_months= int(age )* 12
rounded_fav_num=round(favourite_number,2)

print("/n" + "=" *30)
print("            PROFILE CARD                 ")
print("=" *30)



print(f'Welcome, {full_name}!')
print(f'{full_name.upper()}')
print(f'{full_name.title()}')

print(f'Your age in months is : {age_in_months}')

print(f'favourite No rounded: {rounded_fav_num}')

print("="*30)
print("DATA TYPE VERIFICATION")
print("first_name data type: ",type(first_name))
print("surname data type: ", type(surname)) 
print("Age data type: ", type(age))  
print("Age in months data type: ", type(age_in_months))   
print("favourite number data type: ", type(favourite_number))  

print("="*30)





