import json
import os
 
FILE_NAME = "data.json"
 
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        items = json.load(file)
else:
    items = []
 
 
def save_items():
    with open(FILE_NAME, "w") as file:
        json.dump(items, file, indent=4)
 
 
def display_item(item, number):
    print("Item", number)
    print("Name:", item["name"])
    print("Type:", item["type"])
    print("Location:", item["location"])
    print("-------------------")
 
 
def add_item():
    print("\n--- Add Item ---")
 
    name = input("Enter item name: ").strip()
    if name == "":
        print("Item name cannot be empty.")
        return
 
    item_type = input("Enter Lost or Found: ").strip().title()
    if item_type != "Lost" and item_type != "Found":
        print("Please enter only Lost or Found.")
        return
 
    location = input("Enter location: ").strip()
    if location == "":
        print("Location cannot be empty.")
        return
 
    item = {
        "name": name,
        "type": item_type,
        "location": location
    }
 
    items.append(item)
    save_items()
    print("Item added successfully!")
 
 
def view_items():
    print("\n--- All Items ---")
 
    if len(items) == 0:
        print("No items available.")
    else:
        for index, item in enumerate(items, start=1):
            display_item(item, index)
 
 
def search_item():
    print("\n--- Search Item ---")
    search = input("Enter item name to search: ").strip().lower()
 
    if search == "":
        print("Please enter a search name.")
        return
 
    found = False
    number = 1
 
    for item in items:
        if search in item["name"].lower():
            print("Item found!")
            display_item(item, number)
            found = True
            number = number + 1
 
    if found == False:
        print("Item not found.")
 
 
def filter_items():
    print("\n--- Filter Items ---")
    item_type = input("Enter Lost or Found: ").strip().title()
 
    if item_type != "Lost" and item_type != "Found":
        print("Please enter only Lost or Found.")
        return
 
    found = False
    number = 1
 
    for item in items:
        if item["type"].lower() == item_type.lower():
            display_item(item, number)
            found = True
            number = number + 1
 
    if found == False:
        print("No", item_type, "items available.")
 
 
def show_summary():
    lost_count = 0
    found_count = 0
 
    for item in items:
        if item["type"].lower() == "lost":
            lost_count = lost_count + 1
        elif item["type"].lower() == "found":
            found_count = found_count + 1
 
    print("\n--- Item Summary ---")
    print("Total items:", len(items))
    print("Lost items:", lost_count)
    print("Found items:", found_count)
 
 
while True:
    print("\n===== CAMPUS LOST AND FOUND SYSTEM =====")
    print("1. Add Item")
    print("2. View All Items")
    print("3. Search Item")
    print("4. Filter Lost or Found Items")
    print("5. Show Summary")
    print("6. Exit")
 
    choice = input("Enter your choice: ")
 
    if choice == "1":
        add_item()
    elif choice == "2":
        view_items()
    elif choice == "3":
        search_item()
    elif choice == "4":
        filter_items()
    elif choice == "5":
        show_summary()
    elif choice == "6":
        print("Thank you for using the system!")
        break
    else:
        print("Invalid choice!")
