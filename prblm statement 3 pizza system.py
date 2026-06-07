overall_total = 0

while True:
    size = input("Enter pizza size (small/medium/large): ")

    if size == "small":
        total = 10
    elif size == "medium":
        total = 15
    elif size == "large":
        total = 20
    else:
        print("Invalid pizza size")
        continue

    toppings = int(input("Enter number of toppings: "))

    for i in range(toppings):
        topping = input(f"Enter topping {i+1}: ")

        if topping == "cheese":
            total += 2
        elif topping == "pepperoni":
            total += 3
        elif topping == "olives":
            total += 5
        elif topping == "jalapenos":
            total += 5
        else:
            print("Invalid topping")

    print("Pizza Cost = $", total)
    overall_total += total

    choice = input("Do you want another pizza? (yes/no): ")
    if choice != "yes":
        break

print("Total Bill = $", overall_total)