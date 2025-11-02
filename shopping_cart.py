def add_item(products):
    name = input("Item name: ").lower()
    while True:
        try:
            price = int(input("Price: "))
            break
        except Exception:
            print("Invalid Input. Please enter integers only.")
    while True:
        try:
            quantity = int(input("Quantity: "))
            break
        except Exception:
            print("Invalid Input. Please enter integers only.")

    products[name] = {
        "price" : price,
        "quantity" : quantity
    }
    return products

def remove_item(products):
    view_cart(products)
    delete = input("Enter Item to delete: ")


def view_cart(products):
    print("--- Cart Summary ---")
    print("Item \t Qty \t Price \t Total")
    for k,v in products.items():
        quantity = products[k]['quantity']
        price = products[k]['price']
        print(f"{k} \t {quantity} \t {price} \t {quantity*price}" )

def checkout(products):
    total=0
    for k,v in products.items():
        total +=  products[k]['quantity']*products[k]['price']
    print(f"Subtotal: ${total}")

def remove_item(products):
    view_cart(products)
    key = input("Enter product name to delete: ").lower()
    del products[key]

def update_quantity(products):
    view_cart(products)
    key = input("Enter product name to update its quantity: ").lower()
    while key not in products.keys():
        print("Key doesnot exist")
        key = input("Enter product name to update its quantity: ").lower()



    while True:
        quantity = input("Enter new product quantity: ")
        try:
            quantity = int(quantity)
            break
        except Exception:
            print("Invalid Input")

    products[key]['quantity'] = quantity

def main():
    products = {}
    print(""" 
    Shopping Cart Menu:
        1. Add item
        2. Remove item
        3. Update quantity
        4. View cart
        5. Checkout
        6. Exit
    """)

    while True:
        choice = input("Choice: ")
        try:
            choice = int(choice)
            if choice <1 and choice > 7:
                raise IndexError
        except ValueError:
            print("Invalid Input")
            continue
        except IndexError:
            print("please enter option (1-6)")
            continue
        
        match choice:
            case 1:
                add_item(products)
            case 2:
                remove_item(products)
            case 3:
                update_quantity(products)
            case 4:
                view_cart(products)
            case 5:
                checkout(products)
            case _:
                print("please choose option (1-6)")

    
main()