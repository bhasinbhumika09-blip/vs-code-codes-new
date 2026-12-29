candies=[4,2,1,1,2]
n=len(candies)
extraCandies = 1
arr=[]
b=0
for i in range(0,n):
    b=candies[i]+extraCandies
    arr.append(b)

m=len(arr)
f=False
t=True
h=[]
for i in range(0,n):
    if(arr[i+1]>=candies[i]):
        h.append(t)
       
    else:
        h.append(f)
            

print(candies)
print(arr)

print(h) 


# candies = [4, 2, 1, 1, 2]
# extraCandies = 1

# n = len(candies)
# arr = []
# h = []

# maximum = max(candies)

# for i in range(0, n):
#     b = candies[i] + extraCandies
#     arr.append(b)

# for i in range(0, n):
#     if arr[i] >= maximum:
#         h.append(True)
#     else:
#         h.append(False)

# print(h)