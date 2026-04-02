n=int(input()) # n children
arr=list(map(int,input().split()))  # no.of days
k=int(input()) # no fine days 
def findFine(arr,k):
    total_fine=0 
    for i in range(len(arr)):
        if(arr[i]>k):
            total_fine+=arr[i]-k 
    return total_fine 
print(findFine(arr,k)*2)
        
