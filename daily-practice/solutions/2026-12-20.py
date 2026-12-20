def find_missing_number(nums):
    # n is the total count of numbers expected (including the missing one)
    n = len(nums) + 1
    
    # Sum of first n natural numbers: n * (n + 1) / 2
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    
    return expected_sum - actual_sum

# Sample Input
nums = [1, 2, 4, 5]
print("Missing number:", find_missing_number(nums))  # Output: 3
