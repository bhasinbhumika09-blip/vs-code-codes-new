# Given a valid (IPv4) IP address, return a defanged version of that IP address.
# A defanged IP address replaces every period "." with "[.]".
# Example 1:
# Input: address = "1.1.1.1"
# # Output: "1[.]1[.]1[.]1"


a=input("Enter an IP address:")

for i in range (0,len(a)):
    if(a[i]!="."):
        print(a[i],end="")

    if(a[i]=="."):
        print("[.]",end="")
