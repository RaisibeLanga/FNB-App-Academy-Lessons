contacts=[]

def add_contact():
    name=input("Enter name: ")
    phone=(input("Enter phone number: "))
    email=input("Enter email: ")
    new_contact={"name": name,"phone":phone,"email":email}
    contacts.append(new_contact)

def search_contact(name):
    for contact in contacts:
        if contact['name'].lower()== name.lower():
         return contact
    return None

def delete_contact(name):
   for contact in contacts:
      if contact['name'].lower() == name.lower():
         contacts.remove(contact)
         print(f"\n{name} has been deleted.\n")
         return
   print(f"\n {name} was not found")

def view_all():
   if len(contacts)==0:
      print("\n Your contact book is empty.\n")
      return
   print('\n------Contact Book------')
   for contact in contacts:
      print(f"Name: {contact['name']}")
      print(f"phone: {contact['phone']}")
      print(f"email: {contact['email']}")
      print("-------------------------")


while True:
   print("\n1. Add contact")
   print("2. Search contact")
   print("3. Delete contact")
   print("4. View all contact")
   print("5. Exit")


   choice=input("please choose options (1-5): ")

   if choice == "1":
      add_contact()

   elif choice== "2":
      name=input("Enter the name to search for: ")
      result=search_contact(name)
      if result is not None:
         print(f"\n found:{result['name']},{result['phone']},{result['email']}\n")
      else:
         print(f"\n {name} was not found in your contact book.\n")

   elif choice == "3":
      name=input("Enter the name you want to delete: ")
      delete_contact(name)

   elif choice == "4":
      view_all()
   elif choice== "5":
    print("\n Goodbye!")
    break
   else:
      print('\nInvalid option please choose an option (1-5).\n')
      
      




   
   
   