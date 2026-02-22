price = float(input("Enter the item price: "))

if price >= 100000  :
    discount = price*0.10
else:
    discount=0

total_payment = price - discount

print("total_payment: ",total_payment)
