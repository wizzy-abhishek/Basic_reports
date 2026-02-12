import pandas as pd
import random

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)

categories = ["Electronics", "Clothing", "Grocery", "Books", "Home"]
items = ["Item_A", "Item_B", "Item_C", "Item_D", "Item_E"]

data = []

for i in range(300):
    price = random.randint(50, 5000)
    quantity = random.randint(1, 10)
    data.append([
        random.choice(categories),
        random.choice(items),
        price,
        quantity,
        price * quantity
    ])

sales_data = pd.DataFrame(
    columns=["Category", "Item", "Price", "Quantity", "Total"],
    data=data  
)

print(sales_data.head())

while(True):
    print("What do you want to see? " \
    "\n1. Sales" \
    "\n2. Items" \
    "\n3. Exit")

    main_input = input()
    if(main_input == "1"):
        print("What do you want to see?" \
        "\n1. Total sales data" \
        "\n2. Sales by category" \
        "\n3. Sales by item")
        user_input = input()
        if(user_input == "1"):
            print(sales_data)
            print(f"Total sales amount {sales_data['Total'].sum()}")
        if(user_input == '2'):
            sales_by_cat = sales_data[['Category', 'Total']].groupby("Category").sum()
            print(sales_by_cat)
        if(user_input == '3'):
            sales_by_item = sales_data[['Item', 'Total']].groupby("Item").sum()
            print(sales_by_item)
        
    if main_input == "2":
        print("What do you want to see?"
            "\n1. Items by category"
            "\n2. Items by item name"
            "\n3. Items with quantity less than X")

        item_choice = input()

        if item_choice == "1":
            categories_input = input(
                "Enter categories (comma separated, e.g. Electronics,Books): "
            )

            category_list = [c.strip() for c in categories_input.split(",")]

            result = sales_data[sales_data["Category"].isin(category_list)]
            print(result)

        elif item_choice == "2":
            item = input("Enter item name: ")
            result = sales_data[sales_data["Item"] == item]
            print(result)

        elif item_choice == "3":
            x = int(input("Enter quantity limit: "))
            result = sales_data[sales_data["Quantity"] < x]
            print(result)

    if(main_input == "3"):
        break

print("Thanks")