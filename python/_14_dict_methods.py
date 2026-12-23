marks={
    "bhumi":30,
    "ananya":40,
    "siya":50
}


print(marks.items())      #gives list of key value pairs
print(marks.keys())       #gives list of keys
print(marks.values())     #gives list of values
print(marks.update({"bhumi": 35}))  #updates the value of "bhumi" to 35

print(marks.get("bhumi"))  #gives the value of "bhumi"
print(marks.copy()) 
print(marks.popitem()) 
print(marks.clear()) 