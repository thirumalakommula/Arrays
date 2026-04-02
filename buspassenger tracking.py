n=int(input())
inp_arr=[]
for _ in range(n):
    of,on=map(int,input().split()) 
    inp_arr.append([of,on])
def findMax(inp_arr,n):
    prev_off,prev_on=inp_arr[0]
    maxi=prev_on 
    for i in range(1,n):
        curr_off,curr_on=inp_arr[i]
        maxi=max(maxi,curr_on+prev_on-curr_off)
        prev_on=curr_on+prev_on-curr_off
    return maxi 
print(findMax(inp_arr,n))


