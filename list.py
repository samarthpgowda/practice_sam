n = 153
a=len(str(n))
if (sum(int(d)**a for d in str(n)) == n):
    print("armstrong")

