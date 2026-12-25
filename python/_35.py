# You are given an m x n integer grid accounts where accounts[i][j] is the amount of money the i​​​​​​​​​​​th​​​​ customer has in the j​​​​​​​​​​​th​​​​ bank. Return the wealth that the richest customer has.
# A customer's wealth is the amount of money they have in all their bank accounts. The richest customer is the customer that has the maximum wealth.
# Example 1:
# Input: accounts = [[1,2,3],[3,2,1]]
# Output: 6
# Explanation:
# 1st customer has wealth = 1 + 2 + 3 = 6
# 2nd customer has wealth = 3 + 2 + 1 = 6
# Both customers are considered the richest with a wealth of 6 each, so return 6.



# accounts = [[2,8,7],[7,1,3],[1,9,5]]

accounts = [[1,5],[7,3],[3,5]]
sum = 0
arr=[]
for i in range ( 0 , len ( accounts ) ) :
    for j in range ( 0 , len ( accounts [ i ] ) ) :
        sum = sum + accounts [ i ] [ j ] 
        arr.append(sum)
        # print(arr[i]) 
    print ( f"{i+1}st customer has wealth:",sum)  
    sum = 0   

richest = max(arr)
print("The richest customer has wealth:", richest)
    
    
    
    # The 1nd customer is the richest with a wealth of 17.
