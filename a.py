n= int(input())
for _ in range(n):
    a = list(map(int,input().split()))
    b=0
    b=a.count(1)
    if b==0:
        print ("IN")
    else:
        print("OUT")