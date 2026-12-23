# sets
# different datatypes can be used

d={}      #empty dictionary
e=set()     #empty set

# set me elements repeat mt ho sakte

a={1,3,5,87,2,5,2,5,2,63,2,2,2,2,45,5,5,5}
print(a)

# sets methods

print(a.add(6374))
print(a.copy())

# sets are unordered and unindexed
# sets does not contains duplicate values

b={1,2,3,4,5,6,7,8,9}
print(len(a))
print(a.remove(5))
print(a.pop())
print(a.union(b))
print(a.intersection(b))
print(a.clear())