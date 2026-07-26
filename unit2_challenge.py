password=input("Enter your password: ").strip()

pass1= 'Shibelanga1@'

if password == pass1.strip():
    print("correct password")
else:
    print(f"Your password hint: it starts with {password[0]} and ends with {password[-1]}")






