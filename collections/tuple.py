"""
Topic: Tuples

Definition:
A tuple is an ordered and immutable collection of items.

Operations:
- Creating tuples
- Indexing
- Slicing
- count()
- index()
"""

nums= (1,5,6, "loop")
print(nums)
# nums.pop("loop")
print(nums)
print(nums[0])
print(nums[1:])
print(nums[-3:-1])
print(nums[::-1])
nums = nums + (55,)
print(nums)

nums = nums + ("cat",)
print(nums)
print(type(nums))