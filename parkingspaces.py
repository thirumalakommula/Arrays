
r=int(input())
c=int(input())
res=[]
maxi=0
for _ in range(r):
    col=[]
    for j in range(c):
        while True:
            n=int(input())
            if(n==0 or n==1):
                col.append(n)
                break
            else:
                print('Invalid input') 
    res.append(col)        
print(maxi)
        