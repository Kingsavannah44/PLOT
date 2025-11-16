import numpy as np
#1d
arr1 = np.array([1, 2, 3, 4, 5])
#2d
arr2 = np.array([[10, 20, 30,],[40, 50, 60]])
#3d
arr3 = np.array([[[100, 200, 300],[400, 500, 600],[700, 800, 900]]])
#4d
arr4 = np.linspace(0,1,5)
#5d
arr5 =np.array([1,2,3,4,5,6]).reshape(2,3)
arr5[0]
arr5[1]
#6
arr6 =np.array([1,2,3,4,5,6,7,])
print(arr1.ndim)
print(arr2.ndim)
print(arr3.ndim)
#7
a=np.array([2,4])
b=np.array([1,3])
c=a+b
#8
arr8=np.array([1,2,3,4,5,6])

print(arr4)
print(arr5)
print(arr6)
print(arr6[arr6>3])
print(c)
print(arr8.mean())