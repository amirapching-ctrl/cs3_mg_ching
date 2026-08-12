print("all available toppings are: pepperoni, mushrooms and extra cheese")
print("type -done- when you are finished ordering")
c = 0
while True:
    topping = input("Enter topping: ")
    if topping == "pepperoni":
        c += 1
    elif topping == "mushrooms":
        c += 1
    elif topping == "extra cheese":
        c += 1
    elif topping == "done":
        break
    elif topping not in("pepperoni", "extra_cheese", "done","mushroom"):
        print("not in the menu")
total=1.50*c + 10.00
discount = input("discount code(if available): ")
if discount == "PYTHON20":
    print(f"your total is: {total * 0.80}")
else:
    print(f"your total is: {total}")