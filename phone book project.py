class PhoneBook:
    contacts={}
    def add_number(self):
        name=input("enter te name: ")
        number=int(input("enter te number: "))
        self.contacts[name]=number
        print("number added successfully")

    def search_number(self):
        count=0
        name=input("enter te name to search: ")
        for i in self.contacts:
            if i==name:
                print(f"name is found number={self.contacts[i]} ")
                count=1
        if count==0:
            print("name not found")

    def delete_number(self):
        name=input("enter te name to delete: ")
        if name in self.contacts:
            del self.contacts[name]
            print("number deleted successfully")

    def update_number(self):
        name=input("enter the name to update: ")
        if name in self.contacts:
            new_number=int(input("enter te new number: "))
            self.contacts[name]=new_number
            print("number updated successfully")
        else:
            print("name not found")

    def display_all(self):
            if not self.contacts:
                print("No contacts to display")
            else:
                for name, number in self.contacts.items():
                    print(f"{name} = {number}")


obj=PhoneBook()
while True:
        print("===== PhoneBook Menu =====")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Delete Contact")
        print("4. Update Contact")
        print("5. Display All Contacts")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            obj.add_number()
        elif choice == "2":
            obj.search_number()
        elif choice == "3":
            obj.delete_number()
        elif choice == "4":
            obj.update_number()
        elif choice == "5":
            obj.display_all()
        elif choice == "6":
            print("👋 Exiting book Goodbye!")
            break
        else:
            print("⚠️ Invalid choice! Try again.\n")