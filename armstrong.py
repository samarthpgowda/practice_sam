a=int(input("eneter a number"))
temp=a
digits=len(str(a))
total=0
while temp>0:
    digit =temp%10
    total+=digit**digits
    temp=temp//10
if total==a:
    print("armstrong number")
else:
    print("not armstrong")