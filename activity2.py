actual_cost = float(input("write the cost price: "))
sale_amount = float(input("write the selling price: "))
if sale_amount > actual_cost:
    amount = sale_amount - actual_cost
    print("there is a profit = {0}". format(amount))
else:
    print("There is no pofit")