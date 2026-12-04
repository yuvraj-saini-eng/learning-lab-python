print("a" in "banana")        # True
print("nan" in "banana")      # True  (any run of characters)
print("x" not in "banana")    # True
print("A" in "banana")        # False (case sensitive)
print("" in "banana")         # True  (empty text is in everything)
nums = [1, 2, 3]
print(2 in nums)        # True
print(5 in nums)        # False
print("2" in nums)      # False (text "2" is not the number 2)
print([1, 2] in [[1, 2], [3]])   # True (the item is a list)

print("======")
user= {"name":"Yuvraj", "age":"22"}
print("name" in user)
print("Yuvraj" in user)
print("yuvraj" in user.values())  
print("phone" not in user) 



print("associativr operators")
print(2**3**2)
print(10-5-6)
print(100/10/5)
print(-2**2/5)
print((-2) ** 2)               
print(20 // 3 * 3)            
print(2 * 3 % 4)               
print(2 ** 2 ** 3)             
print(2 ** 3 ** 0)             
print(100 // 10 // 3)          
print(10 - 2 ** 2 * 3)         
print(2 + 3 * 4 ** 2 / 8)      
print("a" + "b" * 2 + "c")     
print(1 < 2 < 3, 3 > 2 > 2)    
print(not True == False)       

a = b = c = 5                  
print(a + b + c)

x = 5                          
x -= 2 * 3
print(x)

p = q = []                     
p.append(1)
print(q)