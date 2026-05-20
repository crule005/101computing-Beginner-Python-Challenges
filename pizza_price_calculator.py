#variable declaration
order_price = 0
size = ""
base = ""
eat_in = ""

#size input
size = input("1. Pick a Size: 'S', 'M', or 'L': ")
while size not in ["S", "M", "L"]:
    print("Invalid option, please try again!")
    size = input("1. Pick a Size: 'S', 'M', or 'L': ")

if size == "S":
    order_price += 6
elif size == "M":
    order_price += 8
elif size == "L": 
    order_price += 10

#base input
base = input("2. Pick a base: 'C', 'T', or 'D': ")
while base not in ["C", "T", "D"]:
    print("Invalid option, please try again!")
    base = input("2. Pick a base: 'C', 'T', or 'D': ")

if base == "T":
    order_price += 1
elif base == "D":
    order_price += 2

#topping input
toppings = int(input("3. Enter your desired amount of toppings: "))
for x in range(toppings):
    order_price += 1.5

#eat in or take away input
eat_in = input("4. Would you like to Eat in? Enter 'Y' or 'N': ")
while eat_in not in ["Y", "N"]:
    print("Invalid option, please try again!")
    eat_in = input("4. Would you like to Eat in? Enter 'Y' or 'N': ")

if eat_in == "Y":
    order_price += 2

#disount code
user_has_code = input("Would you like to enter a discount code? Enter 'Y' or 'N': ")
while user_has_code not in ["Y", "N"]:
    print("Invalid option, please try again!")
    user_has_code = input("Would you like to enter a discount code? Enter 'Y' or 'N': ")

#output
if user_has_code == "Y":
    discount_code = input("Please enter your discount code: ")
    if discount_code == "P1ZZ4":
        order_price = order_price * 0.8
        print("Discount code applied!")
        print("Order Total: ", order_price)
    else:
        print("No discount code was applied.")
        print("Order Total: ", order_price)
else:
    print("Order Total: ", order_price)