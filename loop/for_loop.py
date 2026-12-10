# name = "Yuvraj"
# for ch in name:
#     print(ch.lower())

# items= ["abc",2,"YuPY", 5.6]
# for thing in items:
#     print(thing, type(thing)) 

# for i in range(len(items)):
#     print(i,items[i])

# for vowels
# text = str(input("Enter the alphabets: ").strip())

# if not text:
#     print("can't be a empty!")
# elif text.isdigit():
#     print("can't be a no!")
# elif not text.isalpha():
#     print("can't be a letter")
# else:
#     for ch in text:
#         if ch.lower() in "aeiou":
#             continue
#         print(ch.lower())

# num = input("enter a no: ").strip()
# print(f"The table of {num}")
# if not num:
#     print("Num can't be empty")
# elif not num.isdigit():
#     print("Enter a valid no only not whole no too")
# else:
#     num = int(num)
#     for i in range (1,11):
#         print(f"{num}x{i}= {num*i}")

# total=0
# num= input("Enter the no: ").strip()
# if not num:
#     print("Num can't be empty.")
# elif not num.isdigit():
#     print("Enter a valid no only.")
# else:
#     num = int(num)
#     for i in range (1, num+1):
#         print(i)
#         total+=i

#     print("sum= ", total)


# import math
# fact=1
# num= input("Enter the no: ").strip()
# if not num:
#     print("Num can't be empty.")
# elif not num.isdigit():
#     print("Enter a valid no only.")
# else:
#     num = int(num)
#     for i in range (1, num+1):
#         fact*=i
# print(f"factorial of {num}= ", fact)



# import math
# total =0
# num= input("Enter the no: ").strip()
# if not num:
#     print("Num can't be empty.")
# elif not num.isdigit():
#     print("Enter a valid no only.")
# else:
#     num = int(num)
#     for i in range (0, num):
#         if i%2==0:
#             total += i
#             print(i)
# print(f"sum of even no is = ", total)


# import math
# total =0
# num= input("Enter the no: ").strip()
# if not num:
#     print("Num can't be empty.")
# elif not num.isdigit():
#     print("Enter a valid no only.")
# else:
#     num = int(num)
#     for i in range (1, num+1, 2):
#             total += i
#             print(i)
# print(f"sum of odd no is = ", total)

# import time
# num =input("enter the seconds of timer u want: ").strip()
# if not num:
#     print("Num can't be empty.")
# elif not num.isdigit():
#     print("Enter a valid no only.")
# else:
#     num = int(num)
#     for i in range(num, 0, -1):
#         print(i)
#         time.sleep(1)
# print("Times up!")


nums = [49,5,88,6,3,2,5,6,8,2,55,5,5,6,85,3,5,5,65,8,5,5,5,5,6,]
x = 65
idx=0
for items in nums:
    if items == x:
        print("no found at idx", idx)
        print(items)
        break
    idx +=1
print("done")