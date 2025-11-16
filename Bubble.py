
from array import array

def bubble_sort(arr: array) -> None:
	n = len(arr)
	for end in range(n - 1, 0, -1):
		swapped = False
		for x in range(end):
			if arr[x] > arr[x + 1]:
				arr[x], arr[x + 1] = arr[x + 1], arr[x]
				swapped = True
		if not swapped:
			break
a = array('i',[5,1,4,2,8])
print ("Before:", a)
bubble_sort(a)
print ("After:", a)