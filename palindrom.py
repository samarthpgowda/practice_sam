#reverse of number
num=int(input("enter a number"))
rev=0
temp=num
while num>0:
        digit=num%10
        rev =rev*10+digit
        num=num//10
print("reverse of num",rev)
if temp==rev:
        print("palindrom")
else:
        print("not a plaindrome")
    
