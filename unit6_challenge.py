#The Phone Directory Search
contacts={
    'Louis':'0794589747',
    'Tlhompho':'0764126556',
    'Hlogi':'0829738343'

}

User_input=input("Enter the name youwant to look up: ").lower().strip()

found=False

for name, phone in contacts.items():
    if name.lower() ==User_input.lower():
        print(f"Found {name}'s number is {phone}")
        found=True
        break

    else:
        print("Contact Not Found.")

