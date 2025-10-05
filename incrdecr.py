def rec(n, num):
    if n < 1 or n > num:
        return
    print(n)
    rec(n-1,num)
    print(n)

n = int(input("Enter number : "))
rec(n,n)
