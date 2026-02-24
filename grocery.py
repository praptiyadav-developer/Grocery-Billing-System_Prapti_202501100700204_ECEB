# Take number of items from user
n = int(input("Enter the number of items you want to buy: "))
grocery_list = []

# Check if user exceeds maximum limit
if n > 5:
    print("You can only buy a maximum of 5 items.")
else:
    # Taking item details from user
    for i in range(n):
        item = input("Enter the name of the item: ")
        quantity = input("Enter the quantity: ")
        price = input("Enter the price per unit: ")
        grocery_list.append((item, quantity, price))  # Store as tuple

    # Display grocery list
    print("Your grocery list:")
    for item in grocery_list:
        print("- " + item[0] + " (Quantity: " + item[1] + ", Price: " + item[2] + ")")

    # Calculate total quantity
    total_quantity = 0
    for item in grocery_list:
        total_quantity += int(item[1])
    print("Total number of items: " + str(total_quantity))

    # Calculate total cost
    total_sum = 0
    for item in grocery_list:
        total_sum += int(item[1]) * float(item[2])
    print("Total amount of all items: " + str(total_sum))

    # Apply discount if applicable
    if total_sum > 100:
        totalamount = 0.9 * total_sum
        print("You get a 10% discount! Total amount to pay: " + str(totalamount))
    else:
        print("Total amount to pay: " + str(total_sum))
        print("You need to buy more items to get a discount!")