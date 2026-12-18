def remove_duplicates(nums):
    seen = set()
    result = []
    
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
            
    return result

# Example
print(remove_duplicates([1, 2, 2, 3]))  # Output: [1, 2, 3]
