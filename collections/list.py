# nums=[2,5,44,56,75,525]
# # nums.append(44)
# # print(nums)
# # nums.append(75)
# # print(nums)
# # nums[0]=22
# # print(nums)
# # print(nums[1:4])
# # print(nums[-2])
# # lwesr =nums.pop(3)
# # print(lwesr)
# # # nums.insert(2,99)
# # # print(nums)

# # # print(len(nums)),(sum(nums))

# print(nums[1:5])
# print(nums[0:])
# print(nums[-1], nums[-5])
# print(nums[-6])
# # print(nums[-8])
# print(nums[-6:-1])
# print(nums[-6:])
# print(nums[::-1])

# print(len(nums), sum(nums))
import math
nums = []
for i in range(6):
    value= input("Enter something: ")
    nums.append(value)
print(nums)

last = nums.pop(5)
print(nums)
new = nums.insert(2,"cat")
print(nums)
nums.append("Cheetah")
print(nums)
print(nums[-5:])
print(nums[1:])
print(nums[::-1])
nums.count("cat")
print(nums)
nums= [item.lower() for item in nums]
nums= list(set(nums))
print(nums)
nums.sort()
print(nums)
