
def second_largest(numbers):
    largest = None
    second = None

    for num in numbers:
        if largest is None or num > largest:
            second = largest
            largest = num
        elif num != largest and (second is None or num > second):
            second = num

    return second

numbers = [80, 95, 95, 72]

result = second_largest(numbers)

if result is not None:
    print("Second Largest Number:", result)
else:
    print("No second largest number exists")


assert second_largest([10, 20, 30]) == 20
assert second_largest([5, 5, 5]) is None
assert second_largest([-10, -5, -20]) == -10
assert second_largest([]) is None

print("All test cases passed!")
