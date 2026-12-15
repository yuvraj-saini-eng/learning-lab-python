"""
TOPIC: DICTIONARIES

Definition:
A dictionary is a collection that stores data in key-value pairs.
Each key must be unique and is used to access its corresponding value.

Syntax:
dictionary = {
    key : value
}

Concepts Practiced:
✅ Creating a dictionary
✅ Accessing values using keys
✅ Adding new key-value pairs
✅ Updating existing values
✅ Deleting key-value pairs using del
✅ Checking if a key exists using 'in'
✅ Using get()
✅ Using keys()
✅ Using values()
✅ Using items()
✅ Looping through a dictionary
✅ Creating a dictionary using user input
✅ Preventing duplicate keys
✅ Integer and string keys
✅ Nested dictionaries (basic understanding)

Examples:
student = {
    "name": "Yuvraj",
    "age": 21
}

student["country"] = "India"
student["age"] = 22

for key, value in student.items():
    print(key, value)

Use Cases:
- Storing student records
- User profiles
- API/JSON data
- Configuration settings
- Cricket team/player information
- DevOps and cloud automation data
"""
student={
    "name":"Yuvraj Saini",
    "age": 20,
    "job":"Unemployed🥲",
    "dream":"get a job and us visa"
}
print(student)
print(student["job"])
print(student["dream"])
student["country"] = "India"
print("country" in student )
print("city" in student)
student["age"]=21
print(student)
del student["dream"]
print(student)
student.update({"city": "Jaipur"})
print(student)
student.pop("job")
print(student)

for key, value in student.items():
    print(key, ":", value )

print(student.items())

# player={}
# for i in range(3):
#     key= input("Enter a player position: ")
#     value= input("Enter a player name: ")

#     player[key]= value
# print(player)

# player["3"]="jurel"

# for key, value in player.items():
#     print(key, ":", value)








# rr_squad={}
# while len(rr_squad)<3:
#     key= input("Enter the player position: ")

#     if key in rr_squad:
#         print("position alredy exist")
#     else:
#         value= input("Enter the player name: ")
#         rr_squad[key]=value
# for key, value in rr_squad.items():
#     print(key,":", value)

# print(rr_squad["1"])