n = [10,20,30,40,50]
x = 30 

def linear_search(arr, target):
	for i, val in enumerate(arr):
		if val == target:
			return i
	return -1

print(linear_search(n, 30))
