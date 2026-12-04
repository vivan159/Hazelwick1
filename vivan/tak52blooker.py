
shopping_list = ["milk", "bread", "baked beans", "bananas", "butter", "battleship"]

user_input = input("Enter an item from the shopping list: ").lower()

if user_input in shopping_list:
    print("Found")
else:
    print("Not found")