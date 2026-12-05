print("<-------shoping cart calculator--------")

item= str(input("Enter the items u want to purchased: ")).strip()
quantity= float(input("Enter the quntity u want: "))
price= float(input("Enter the price: "))
discount= float(input("Enter the discount u get: "))

total= price*quantity
discount_amount= total *(discount/100)
final_price= total - discount_amount

print(f"\nItem: {item.title()}")
print(f"Total price: ${total:.2f}")
print(f"Discount price: ${discount_amount:.2f}")
print(f"Final price: ${final_price:.2f}")
