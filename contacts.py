import json
import os 


contacts = {
    "emeka": "09012345678",
    "bola": "08098765432"
}

def load_contacts():
    global contacts
    if os.path.exists("contacts.json"):
        with open("contacts.json", "r") as file:
            contacts = json.load(file)
    

def add_contact():
    adding_name = input('Enter name: ')
    adding_num = input('Enter number: ')
    if adding_name in contacts:
        print('Contact already exists')
        return
    contacts.update({adding_name: adding_num})
    print(f'Contact {adding_name} added with number {adding_num}')


def view_contacts():
    for key, value in contacts.items():
        print(f'Name: {key}, Number: {value}')


def save_contacts():
    with open("contacts.json", "w") as file:
        json.dump(contacts, file, indent=4)

def update_contacts():
    name = input('Enter name: ')
    if name in contacts:
        num = input('Enter number: ')
        contacts.update({name: num})
        print(f'Contact {name} updated with number {num}')
    elif name not in contacts:
        add_contact_ = input('Contact not found. \nDo you want to add this contact? (yes/no)').lower()
        if add_contact_ == 'yes':
            add_contact()
        else:
            print('No changes made')


def delete_contacts():
    name = input('Enter name: ')
    if name in contacts:
        contacts.pop(name)
    else:
        print('Contact does not exist')


save_contacts()
load_contacts()

while True:
    your_orders = input('What do you wanna do?\nView \nAdd \nDelete \nUpdate \n --').lower()
    
    if your_orders == 'view':
        view_contacts()
    elif your_orders == 'add':
        add_contact()
    elif your_orders == 'delete':
        delete_contacts()
    elif your_orders == 'update':
        update_contacts()
    elif your_orders == 'quit':
        print("Exiting Contact Book...")
        break
    else:
        print('Invalid Order')