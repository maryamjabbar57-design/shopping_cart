# Global variables
cart = {}
total_items = 0


# 1. Add to cart
def add_to_cart(item, quantity):
    global cart, total_items

    if quantity <= 0:
        print("Invalid quantity!")
        return

    if item in cart:
        cart[item] += quantity
    else:
        cart[item] = quantity

    total_items += quantity
    print(f"Added {quantity} {item}. Total items: {total_items}")


# 2. Remove from cart
def remove_from_cart(item, quantity):
    global cart, total_items

    if item not in cart:
        print("Item not found!")
        return

    if quantity <= 0 or quantity > cart[item]:
        print("Invalid quantity!")
        return

    cart[item] -= quantity
    total_items -= quantity

    if cart[item] == 0:
        del cart[item]

    print(f"Removed {quantity} {item}. Total items: {total_items}")


# 3. Check item quantity
def check_item(item):
    return cart.get(item, 0)


# 4. Display cart
def display_cart():
    print("\n--- Shopping Cart ---")

    if not cart:
        print("Cart is empty")
    else:
        for item, qty in cart.items():
            print(f"{item}: {qty}")

    print("Total items:", total_items)


# 🔹 Main program (testing)
add_to_cart("apple", 3)
add_to_cart("banana", 2)
display_cart()

remove_from_cart("apple", 1)
display_cart()

print("Apples in cart:", check_item("apple"))