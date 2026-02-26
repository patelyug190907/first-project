def show(n):
    if(n==0):
        return 0
    print(n)
    return show(n-1) +1

sum=show(5) 
print(sum)
def fact(n):
    if(n==0 or n==1):
        return 1
        return fact(n-1)*n

print(fact(5))