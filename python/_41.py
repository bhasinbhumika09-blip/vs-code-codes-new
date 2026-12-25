# Given an integer n, return a string array answer (1-indexed) where:

# answer[i] == "FizzBuzz" if i is divisible by 3 and 5.
# answer[i] == "Fizz" if i is divisible by 3.
# answer[i] == "Buzz" if i is divisible by 5.
# # answer[i] == i (as a string) if none of the above conditions are true.


n=int(input("number of elements in array:"))
i=0
arr=[]
for i in range (1,n):
    if(i%5==0 and i%3==0):
        a=FizzBuzz
        arr.append(a)
    elif(i%3==0):
        a=Fizz
        arr.append(a)
    elif(i%5==0):
        a=Buzz
        arr.append(a)
    else:
        arr.append(i)

print(arr())