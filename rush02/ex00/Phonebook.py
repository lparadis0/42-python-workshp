class Phonebook:
    def __init__(self):
        self.contacts = {}

    def add_contact(self):
        phone = input("numero di telefono: ")
        name = input("nome: ")
        self.contacts[phone] = name

    def remove_contact(self):
        phone = input("numero di telefono: ")
        if phone in self.contacts:
            del self.contacts[phone]

    def contact_list(self):
        print(self.contacts)


phonebook = Phonebook()

while True:
    action = input("cosa vuoi fare dopo (ADD, REMOVE, LIST, CLOSE): ")

    if action == "ADD":
        phonebook.add_contact()
    elif action == "REMOVE":
        phonebook.remove_contact()
    elif action == "LIST":
        phonebook.contact_list()
    elif action == "CLOSE":
        break