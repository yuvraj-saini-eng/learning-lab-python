hungry= True
money= input("Enter a amount of money u've: ")
restaurantopen= True

if not money:
    print("Amount can't be zero")
else:
    money= float(money)
    if hungry:
        if money ==0:
            print("Just sleep")
        elif money >=1000:
            print("Have a party")
        elif 100< money <500:
            print("have something good to eat")

            if restaurantopen:
                print("Eat in restaurant")
            else:
                print("order in")
        else:
            print("Just sleep")
    else:
        print("We won't eat")