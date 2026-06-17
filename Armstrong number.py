n=153
c=0
s=0
x=n
while(n):
    a=n%10
    s=s+a**c
    n=n//10
    if(x==s):
        print("Armstrong")
    else:
        print("Not armstrong")