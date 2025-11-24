student = {
    "name": "Ali",
    "age": 22,
    "grade": "A"
}

print(student["name"])   # Ali
print(student["age"])    # 22

student["semester"] = 5

student["age"] = 23

del student["grade"]
student.pop("age")


student.keys()      # returns all keys
student.values()    # returns all values
student.items()     # returns (key,value) pairs

for key, value in student.items():
    print(key, ":", value)


school = {
  "student1": {"name": "Ali", "age": 22},
  "student2": {"name": "Sara", "age": 21}
}

print(school["student2"]["name"])   # Sara

