numbers = [45, 23, 67, 89, 12, 56]
max_value = numbers[0]
max_index = 0
for index,value in enumerate(numbers):
    if value > max_value:
        max_value = value
        max_index = index
print("Maximum value:", max_value)
print("Index of maximum value:", max_index)
