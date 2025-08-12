def calculate_discount(price, discount_percent):

    final_price=price -(price*discount_percent/100)

    if discount_percent>=20:
        print(f"final price is {final_price}")  
    else:      
        print(f"final price is {price}")

price=input("Enter the price of the item: ")
discount_percent=input("Enter the discount percentage: ")
if discount_percent=="":
    print(f"Total price is: {price}")
else:
 calculate_discount(float(price), float(discount_percent))

