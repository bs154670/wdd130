def main():
    shopping_cart = []
    while True:
        print("\nPlease select one of the following: ")
        print("1. Add item")
        print("2. View cart")
        print("3. Remove item")
        print("4. Compute total")
        print("5. Quit")
        action = input("Please enter an action: ")
        
        if action == '1':
            item_name = input("What item would you like to add? ")
            item_price = float(input(f"What is the price of '{item_name}'? "))
            shopping_cart.append((item_name, item_price))
            print(f"'{item_name}' has been added to the cart.")
        
        elif action == '2':
            if not shopping_cart:
                print("The shopping cart is empty.")
            else:
                print("The contents of the shopping cart are:")
                for index, (name, price) in enumerate(shopping_cart, start=1):
                    print(f"{index}. {name} - ${price:.2f}")
        
        elif action == '3':
            if not shopping_cart:
                print("The shopping cart is empty.")
            else:
                item_number = int(input("Which item would you like to remove? "))
                if 1 <= item_number <= len(shopping_cart):
                    removed_item = shopping_cart.pop(item_number - 1)
                    print(f"Item '{removed_item[0]}' removed.")
                else:
                    print("Invalid item number.")
        
        elif action == '4':
            total_price = sum(price for _, price in shopping_cart)
            print(f"The total price of the items in the shopping cart is ${total_price:.2f}")
        
        elif action == '5':
            print("Thank you. Goodbye.")
            break
        
        else:
            print("Invalid action. Please try again.")
if __name__ == "__main__":
    main()