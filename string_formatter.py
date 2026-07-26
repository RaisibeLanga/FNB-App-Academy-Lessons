User_first_name= input("Enter your first name: ")
User_last_name= input("Enter your last name: ")
User_bio= input("Enter short bio message: ").strip()

username = (f"{User_first_name[0]}{User_last_name}")

print("----------USER DETAILS--------")

print(f"Your username is:{username.lower()}")
print(f"Your first name is: ",User_first_name.title())
print(f"Your bio is: {User_bio}")
print(f"The total number of characters in your bio is: ",len(User_bio))
print(f"{User_bio.replace('I am', 'im')}")



