def calculate_discount(price, discount_percent):
    #check if the discount is 20 or more.
    if discount_percent >= 20:
        #Now work out the discount
        discount = (price * discount_percent) / 100
        #remove discount from price
        return price - discount
    else:
        return price

# get information from user
price = float(input("Price: "))
discount_percent = float(input("Discount %: "))

# check the result
final_price = calculate_discount(price, discount_percent)

if discount_percent >= 20:
    print("Final price is", final_price)
else:
    print("No discount, price is", price)
