from array import array
def selection_sort(arr:array)->None:
    n= len(arr)
    for i in range(n-1):
        min_idx=i
        for j in range(i+1, n):
            if(arr[j]< arr[min_idx]):
                min_idx =j
                
            if min_idx != i:
              arr[j], arr[min_idx ]= arr[min_idx],arr[j]

a = array('i',[5,1,4,2,8])
print ("Before:", a)
selection_sort(a)
print ("After:", a)
    
            