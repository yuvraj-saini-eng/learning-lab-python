"""
Topic: Sets

Definition:
A set is a collection of unique values.

Operations:
- Creating sets
- Indexing
- Slicing
- count()
- index()
"""
series= {1,"kio",5,"kio"}
print(series)


series.add("tiger")
print(series)
print(len(series))
series.add("cat")
print(series)
series.remove("cat")
print(series)
print("tiger" in series)
print("lion" in series)