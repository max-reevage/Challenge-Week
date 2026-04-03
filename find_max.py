import numbers

def find_max(nums):
    max_value = nums[0]
    for num in nums:
        if num > max_value:
            max_value = num
    return max_value

nums = [13, 56, 32, 28, 69, 47]
print(find_max(nums))