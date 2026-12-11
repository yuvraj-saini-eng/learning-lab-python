# for i in range(4):
#     for j in range(2):
#         print(i,j)

# for floor in range(1,4):
#     for room in range(1,3):
#         print("floor",floor , "room", room )

# for l in range(1,5):
#     for m in range(1,l+1):
#         print(m, end =" ")
#     print()

# print("<---->")

# for y in range(5):
#     for x in range(4):
#         print(x,end=" ")
#     print()


# for i in range (1,6):
#     for j in range(1, i +1):
#         print(i, end=" ")
#     print()

# for i in range (1,5):
#     for j in range(1,5):
#         print(i+j, end=" ")
#     print()


# for i in range(1,5):
#     for j in range(1,5):
#         print(i*j, end=" ")
#     print()

# for i in range (1,5):
#     for j in range(1, i+1):
#         print(i*j, end=" ")
#     print()


# for var1 in range(1,5):
#     if var1==2:
#         break
#     print(f"outer loop {var1}")
#     for var2 in range(2,5):
#         if var2==3:
#             continue
#         print(f"inner loop: {var1*var2}")
#     print("outside the inner loop for", var1)

# print("I'm here👋")


# i =1
# while i<=10:
#     j=1
#     while j<=10:
#         print("@", end="  ")
#         j+=1
#     print()
#     i+=1

i=1
while i<=5:
    j=1
    while j<=i:
        print(j, end=" ")
        j+=1
    print()
    i+=1