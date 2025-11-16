# children_drink was added to the menu called (children_drink_menu)
# adult_drink was added to the menu called (adult_drink_menu) just to spice things up
# the word "Achalugo" was added as a name when asking for payment amount

childmeal = 8.60 # This is a float
adultmeal = 11.30 # This is a float
adult_no = 8 # This is an int
children_no = 4 # This is an int
adult_drink = 1.0 # This is a float
children_drink = 1.2 # This is a float

# Promp the user for the prices
childmeal = input("what is the price of a childmeal?")
adultmeal = input("what is the price of an adultmeal?")
adult = input("how many adult are there?")
children = input("how many children are there?")
adult_drink = input("what is the price of adultdrink?")
children_drink = input("what is the price of childrendrink")

# Prices are going to be displayed
children_menu = float(children_no) * float(childmeal)
print(f"the children menu price is ${children_menu}")

adult_menu = float(adultmeal) * int(adult_no)
print(f"the adult menu price is ${adult_menu}")

adult_drink_menu = int(adult_no) * float(adult_drink)
print(f"the adult drink menu price is ${adult_drink}")

children_drink_menu = int(children_no) * float(children_drink)
print(f"the children drink menu price is ${children_drink}")

# total prices of itmes before tax
subtotal = children_menu + adult_menu + adult_drink_menu + children_drink_menu
print(f"the subtotal is ${subtotal:.2f}")
#  The tax amount is given
sales_tax_rate = 3.4 # This is a float
sales_tax_rate = input("what is the sales_tax_rate")
# Total amount is given (plus tax)
sales_tax = float(subtotal) * float(sales_tax_rate) / 100
print(f"the sales tax is ${sales_tax:.2f}")

total = subtotal + sales_tax
print(f"the total is ${total:.2f}") 

# Amount given
payment_amount = 146.5 # This is an int
payment_amount = input("what is the payment amount Achalugo?")
# Change collected
change = float(payment_amount) - float(total)
print(f"the change is ${change:.2f}")