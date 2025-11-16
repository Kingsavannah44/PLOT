import array as arr
a = arr.array('i', [10, 15, 17]) 
print(a)

a.insert(2, 30)  
print(a)
a.remove(30)
print(a)