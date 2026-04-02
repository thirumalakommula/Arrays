
s=input()
res=''
for i in s:
    if(i in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
        res+=' '+i.lower() 
    else:
        res+=i 
print(res.lstrip())
