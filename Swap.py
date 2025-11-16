def sort_near_sorted(nums):
    swaps = 0
    n = len(nums)
    
    for i in range(n - 1):
        
        while i < n - 1 and nums[i] > nums[i + 1]:
            nums[i], nums[i + 1] = nums[i + 1], nums[i]
            swaps += 1
           
            if i > 0:
                i -= 1
            else:
                break

    return swaps
nums = [2, 1, 3, 4]
swaps = sort_near_sorted(nums)
print("Sorted:", nums)       
print("Swaps:", swaps)       