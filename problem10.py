#Print Fibonacci series up to N terms
def fibonacci(n):
    a=0
    b=1
    print(a)
    print(b)
    for i in range(2,n+1):
        c=a+b
        a=b
        b=c
        print(c)
n=int(input())
print(fibonacci(n))
