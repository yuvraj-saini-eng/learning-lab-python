# name= input("Enter ur'e name: ").strip()
# n=1
# if not name:
#     print("name can't be empty")
# else:
#     while n<=5:
#         print(f"hello {name}")
#         n += 1

# i=0
# while i<=10:
#     i+=2
    # if i==6:
    #     continue
#     # print("continue statement pass here")
#     print(i)
#     # else:
#     # print(i)
# print("loop done")

# i=0
# while i<=10:
#     if i==6:
#         break
#     print(i)
#     i+=1

# print("---number---")
# i=0
# while i<=10:
#     print(i)
#     i+=1

# l=1
# while l<=20:
#     if l % 2 == 0:
#         print(l)
#     l+=1

total=0
n=0

while n<100:
    total+=n
    n +=2
    print(n)
print(total)

# i=1
# while i<=10:
#     print(f"7 x {i} = {7*i}")
#     i += 1


# name = input("Enter ur name: ").strip()
# while not name:
#     print("Name cann't be empty")
#     name = input("Enter ur name:").strip()
# else:
#     print(f"hello {name}")


# food = input("Enter the ur food name: ").strip()

# while food.lower() !="q":
#     if not food:
#         food= input("Enter the food name pls: ").strip()
#     elif "q" in food.lower(): 
#         print("Sorry, food names with the letter q are not allowed")
#     else:
#         print(f"You like {food}")
#     food = input("Enter another food (q to exit): ").strip()
# print("bye👋")


# while True:
#     raw = input("Enter the no: ").strip()
#     if not raw:
#         print("Number can't be empty.")
#     elif not raw.isdigit():
#         print(f"{raw} is not a whole no")
#     elif not 1<= int(raw) <= 20:
#         print(f"{raw} is out of range")
#     else:
#         break

# num = int(raw)
# print(f"the no is {num}")
# print("bye👋")

# import time

# num = int(input("Enter a timer"))
# while num > 0:
#     print(num)
#     num-=1
#     time.sleep(1)
