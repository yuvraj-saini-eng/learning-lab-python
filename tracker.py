grocery= []
next_item =1

while True:
    print("\n Grocery tracker")
    print("1. Add item")
    print("2. List item")
    print("3. Update item")
    print("4. Delete item")
    print("5. Search item")
    print("6. Total bill")
    print("7. Quit")


    choice= input("Enter the choice from 1-6: ").strip()

    if choice== "1":
            item= input("Enter the item u want to purchased: ").strip()
            quantity= int(input("How much quantity u want: "))
            price= float(input("Enter the price of item: "))

            item_data={
                "id": next_item,
                "item": item,
                "quantity": quantity,
                "price": price
            }
            grocery.append(item_data)
            next_item += 1
            print("Added")

            pass
    elif choice=="2":

        for item in grocery:
            print(
                  f'ID: {item["id"]} | '
                  f'ITEM: {item["item"]} | '
                  f'QUANTITY: {item["quantity"]}'
             )
        pass
    elif choice=="3":
        entered_id= int(input("Which ID to update: "))
        entered_quantity= int(input("What QUANTITY to want: "))
        for item in grocery:
             if item["id"]== entered_id:
                 item["quantity"] = entered_quantity
                 print("Quantity Updated!")
        pass
    elif choice=="4":
        deleted_item_id= int(input("Enter the ID of the item u want to delete: "))
        for item in grocery:
             if item["id"]==deleted_item_id:
                  grocery.remove(item)
                  print("ITEM DELETED!")
        pass
    elif choice=="5":
         search_item = input("Enter item name: ").strip().lower()
         for item in grocery:
              if item["item"]==search_item:
                   print("FOUND")
                   print(
                            f'ID: {item["id"]} | '
                            f'ITEM: {item["item"]} | '
                            f'QUANTITY: {item["quantity"]}'
                        )
         pass
    elif choice=="6":
        print("\n--- BILL ---")
        total = 0
        for item in grocery:
             item_total = item["quantity"] * item["price"]
             print(
            f'ITEM: {item["item"]} | '
            f'{item["quantity"]} x ${item["price"]} = ${item_total:.2f}'
            )
             total += item_total

        print(f"\nTotal Bill = ${total:.2f}")
        pass
    elif choice=="7":
        print("Goodbye!")
        print("Thanks for doing shopping from us!")
        break
    else:
        print("Chosse no between 1 to 8")