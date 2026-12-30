digits = [1,2,3]
# digits = [4,3,2,1]
# digits = [9,9,9,9]
# digits = [9]

n = len(digits)

for i in range(n-1, -1, -1):

    if digits[i] < 9:
        digits[i] += 1
        print(digits)

    else:
        digits[i] = 0
print([1] + digits) 